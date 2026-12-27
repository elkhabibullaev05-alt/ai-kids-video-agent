#!/usr/bin/env python3
"""Cloud worker — one per channel, one per server. No Claude inside.

    python3 cloud/worker.py CHANNEL            # cron, every 20 min (flock keeps one copy running)
    python3 cloud/worker.py CHANNEL --quick    # pipeline test: 2 s of video, no upload, no push

Claude writes the stories into cloud/queue/<CHANNEL>/<id>.json (see cloud/WRITER.md).
This worker: git pull → sync scheduled slots from YouTube → upload anything pending → take the oldest job →
similarity check (no look-alike videos) → voices → Blender render → music → assemble → thumbnail →
rek-ball gate (≥ 85) → Shorts → scheduled upload (made-for-kids flag, 7 languages) →
cloud/results/<CHANNEL>/<id>.json + status.json → git push.  Claude's daily review reads the results.
"""
import datetime as dt
import difflib
import glob
import json
import os
import re
import shutil
import signal
import socket
import subprocess
socket.setdefaulttimeout(300)  # 2026-11-06: a dead connection must fail (and retry next run), never hang a worker for hours
import sys
import time
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CH = sys.argv[1] if len(sys.argv) > 1 else sys.exit("usage: worker.py CHANNEL [--quick]")
QUICK = "--quick" in sys.argv
CFG = json.load(open(os.path.join(ROOT, "cloud", "channels.json")))[CH]
HOME = os.environ.get("KANAL_HOME", os.path.expanduser(f"~/kanal/{CH}"))
WORK = os.path.join(HOME, "work")
STATE_F = os.path.join(HOME, "state.json")
TOKEN = os.path.join(HOME, "token.json")
BL = os.environ.get("BLENDER", "/opt/bl/blender-4.2.3-linux-x64/blender")
PY = sys.executable
ENG = os.path.join(ROOT, CFG["engine"]) if CFG.get("engine") != "none" else ""
Q, DONE, REJ, RES = (os.path.join(ROOT, "cloud", d, CH) for d in ("queue", "done", "rejected", "results"))
GATE = 85
NOW = dt.datetime.now(dt.timezone.utc)
for d in (WORK, Q, DONE, REJ, RES):
    os.makedirs(d, exist_ok=True)


def log(*a):
    print(dt.datetime.now(dt.timezone.utc).strftime("%m-%d %H:%M:%S"), *a, flush=True)


def sh(cmd, cwd=None, check=True, timeout=None):
    log("$", " ".join(str(c) for c in cmd)[:220])
    # 2026-11-10 watchdog: Funny Rank + Bolt hung for hours on the browser-handoff "git push" — subprocess.run's
    # timeout killed only git, its git-remote-https child kept the output pipe open, so the run never returned and
    # held the channel's lock (no video for ~24 h). Own process group + kill the whole group on timeout, and never
    # let git wait for a username/password prompt.
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    pr = subprocess.Popen([str(c) for c in cmd], cwd=cwd or ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, env=env, start_new_session=True)
    try:
        out, err = pr.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(pr.pid, signal.SIGKILL)
        except OSError:
            pass
        try:
            out, err = pr.communicate(timeout=30)
        except Exception:
            out, err = "", ""
        raise RuntimeError(f"{os.path.basename(str(cmd[1] if len(cmd) > 1 else cmd[0]))} timed out after {timeout} s")
    p = subprocess.CompletedProcess(pr.args, pr.returncode, out, err)
    if check and p.returncode:
        raise RuntimeError(f"{os.path.basename(str(cmd[1] if len(cmd) > 1 else cmd[0]))} failed: {(p.stderr or p.stdout)[-800:]}")
    return p


def load_state():
    try:
        return json.load(open(STATE_F))
    except Exception:
        return {"taken": [], "pending": [], "titles": []}


def save_state(st):
    json.dump(st, open(STATE_F + ".tmp", "w"), indent=1)
    os.replace(STATE_F + ".tmp", STATE_F)


# ---------------------------------------------------------------- git
def git(*a, check=True):
    return sh(["git", *a], check=check, timeout=600)


class _GitLock:
    """Several channel workers may share one repo (Windows PC mode): one git operation at a time."""
    def __enter__(self):
        import fcntl
        self.f = open("/tmp/kanal-git.lock", "w"); fcntl.flock(self.f, fcntl.LOCK_EX)
    def __exit__(self, *a):
        self.f.close()


def pull():
    with _GitLock():
        git("pull", "-q", "--rebase", "--autostash", check=False)


def push(msg, paths):
    if QUICK:
        return
    with _GitLock():
        _push(msg, paths)


def _push(msg, paths):
    for p in paths:
        git("add", "-A", "--", p, check=False)
    if not git("diff", "--cached", "--quiet", check=False).returncode:
        return
    # 2026-12-16 watchdog: a stale .git/refs/heads/main.lock made this commit raise in every run, so every channel
    # worker died at its first status update and nothing was made for 14 h. Git trouble must never stop videos:
    # log it and carry on (results are committed on the next run once pc_git_heal.sh has cleared the lock).
    if git("-c", "user.name=kanal-worker", "-c", "user.email=worker@kanal.local", "commit", "-qm", f"[{CH}] {msg}",
           check=False).returncode:
        log("git commit failed (will retry next run)")
        return
    for _ in range(5):
        if not git("push", "-q", "origin", "HEAD:main", check=False).returncode:
            return
        git("pull", "-q", "--rebase", check=False)
    log("push failed (will retry next run)")


def status(stage, **kw):
    st = load_state()
    d = dict(channel=CH, host=socket.gethostname(), time=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
             stage=stage, queue=len(glob.glob(os.path.join(Q, "*.json"))), pending=len(st["pending"]), **kw)
    json.dump(d, open(os.path.join(RES, "status.json"), "w"), indent=1)


# ---------------------------------------------------------------- YouTube
_yt = None
NET_PREFIX = "internet:"
_NET_WORDS = ("ssl", "name resolution", "nameresolution", "getaddrinfo", "timed out", "timeout", "connection",
              "unable to find the server", "max retries", "temporarily unavailable", "network is unreachable",
              "remote end closed", "decryption failed", "wrong version number", "eof occurred")


def _is_net(e):
    """True for connection problems (retry later), False for real token problems such as invalid_grant."""
    txt = f"{type(e).__name__} {e}".lower()
    if "invalid_grant" in txt or "unauthorized_client" in txt or "invalid_client" in txt:
        return False
    if isinstance(e, (OSError, socket.timeout, ConnectionError)):
        return True
    return any(w in txt for w in _NET_WORDS)


def yt():
    global _yt
    if _yt is None:
        import youtube_up
        # safety: upload only with a token that belongs to THIS channel. If the owner picked the channels in a
        # different order while signing in, the right token sits in another channel's folder — use that one.
        seen, net_err, fails = [], None, []
        for tok in [TOKEN] + sorted(glob.glob(os.path.join(os.path.dirname(HOME), "*", "token.json"))) + \
                sorted(glob.glob("/mnt/c/Users/*/Documents/*/token.json")):  # the owner's local agents (sleeptube…), read only
            if tok in seen or not os.path.exists(tok):
                continue
            seen.append(tok)
            cid = None
            for attempt in range(3):  # a network blip must not look like a missing token (2026-10-28)
                try:
                    c = youtube_up.client(tok)
                    cid = youtube_up.my_channel_id(c)
                    break
                except Exception as e:
                    if _is_net(e):
                        if attempt < 2 and net_err is None:
                            log("network error, retry in 20 s:", tok, str(e)[:120])
                            time.sleep(20)
                            continue
                        net_err = e  # network is down: later tokens get no extra retries
                    log("token check failed:", tok, str(e)[:120])
                    fails.append(f"{tok}: {str(e)[:80]}")
                    break
            if cid and cid != CFG["id"]:
                fails.append(f"{tok}: other channel {cid}")
            if cid == CFG["id"]:
                _yt = c
                if tok != TOKEN:
                    log("using token from", tok)
                break
        if _yt is None:
            if net_err is not None:
                raise SystemExit(f"{NET_PREFIX} YouTube'ga ulanib bo'lmadi ({str(net_err)[:160]}) — keyingi ishda qayta uriniladi.")
            why = "; ".join(fails[:4]) if fails else "no token.json found (looked in " + TOKEN + ")"
            raise SystemExit(f"no token for {CFG['name']} ({CFG['id']}) — stop. {why}"[:600])
    return _yt


def sync_from_youtube(st):
    """Scheduled (private + publishAt) videos and recent titles straight from the channel — no double booking."""
    y = yt()
    up = y.channels().list(part="contentDetails", id=CFG["id"]).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, titles = [], []
    req = y.playlistItems().list(part="contentDetails,snippet", playlistId=up, maxResults=50)
    for _ in range(4):  # last 200 uploads
        r = req.execute()
        for it in r.get("items", []):
            ids.append(it["contentDetails"]["videoId"]); titles.append(it["snippet"]["title"])
        req = y.playlistItems().list_next(req, r)
        if not req:
            break
    taken, overdue = [], {}
    for i in range(0, len(ids), 50):
        for v in y.videos().list(part="status,contentDetails", id=",".join(ids[i:i + 50])).execute().get("items", []):
            pa = v["status"].get("publishAt")
            # 2026-11-18 watchdog: scheduled videos on max/ufc/dough/hollow/sleep/milo/bolt stayed PRIVATE after their
            # publishAt (RSS + watch page = "private video"). Record why (uploadStatus / rejection / failure) so the
            # watchdog and the owner can see it; read-only, nothing on YouTube is changed here.
            if pa and pa < NOW.isoformat() and v["status"].get("privacyStatus") == "private":
                s = v["status"]
                overdue[v["id"]] = {k: s.get(k) for k in ("publishAt", "uploadStatus", "rejectionReason",
                                                          "failureReason", "privacyStatus", "license", "embeddable")}
            if pa and pa > NOW.isoformat():
                dur = v["contentDetails"].get("duration", "")
                # 2026-11-14 review: hours were missing ("PT3H" -> 0 s -> "short"), so 3-hour sleep videos never counted
                # as longs ahead and the sleep maker kept making one every ~2 h (13 days of longs scheduled)
                m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", dur)
                secs = (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 999
                taken.append({"t": pa.replace(".000Z", "Z"), "kind": "short" if secs <= 60 else "long"})
    # 2026-11-18 15:xx watchdog: our OWN scheduled ids (results/<CH>/*.json) past publishAt were "unavailable" on
    # YouTube (ufc/hollow/dough/max/sleep/milo) while overdue.json stayed empty -> they are no longer in the uploads
    # playlist. Check them by id (read-only) and record status or "gone" so the cause is visible.
    try:
        lo = (NOW - dt.timedelta(hours=72)).isoformat()
        mine = {}
        for f in glob.glob(os.path.join(RES, "*.json")):
            try:
                d = json.load(open(f))
            except Exception:
                continue
            if not isinstance(d, dict):
                continue
            its = ([d["long"]] if isinstance(d.get("long"), dict) else []) + [s for s in (d.get("shorts") or []) if isinstance(s, dict)]
            for it in its:
                pa, vid = it.get("publish_at") or "", it.get("video")
                if vid and pa and lo < pa.replace("Z", "+00:00") < NOW.isoformat():
                    mine[vid] = pa
        ids_m = list(mine)
        seen = set()
        for i in range(0, len(ids_m), 50):
            for v in y.videos().list(part="status", id=",".join(ids_m[i:i + 50])).execute().get("items", []):
                seen.add(v["id"])
                s = v["status"]
                if s.get("privacyStatus") != "public" or s.get("uploadStatus") not in (None, "processed"):
                    overdue[v["id"]] = {k: s.get(k) for k in ("publishAt", "uploadStatus", "rejectionReason",
                                                              "failureReason", "privacyStatus", "embeddable")}
                    overdue[v["id"]]["planned"] = mine[v["id"]]
        for vid in ids_m:
            if vid not in seen:
                overdue[vid] = {"gone": True, "planned": mine[vid],
                                "note": "not returned by videos.list: deleted/removed by YouTube or other channel"}
    except Exception as e:
        log("own scheduled check failed:", str(e)[:160])
    try:
        json.dump({"checked": NOW.isoformat(timespec="minutes"), "videos": overdue},
                  open(os.path.join(RES, "overdue.json"), "w"), indent=1)
        if overdue:
            log("OVERDUE (still private after publishAt):", json.dumps(overdue)[:600])
    except Exception as e:
        log("overdue.json write failed:", e)
    # 2026-11-18 18:xx watchdog: scheduled (private) videos are often NOT returned by the uploads playlist, so
    # "taken" missed them and the phantom-slot cleanup below dropped their reservations -> double booking
    # (doughbros: 2 videos at 18 Nov 19:45, 19 Nov 18:15, 20 Nov 18:15) and empty days in between.
    # Our own results/<CH>/*.json are written only after a successful upload, so their future publish_at
    # values are real reservations: add them to "taken".
    try:
        have = {x["t"] for x in taken}
        for f in glob.glob(os.path.join(RES, "*.json")):
            try:
                d = json.load(open(f))
            except Exception:
                continue
            if not isinstance(d, dict):
                continue
            its = ([("long", d["long"])] if isinstance(d.get("long"), dict) else []) + \
                  [("short", s) for s in (d.get("shorts") or []) if isinstance(s, dict)]
            for kind, it in its:
                pa = (it.get("publish_at") or "").replace(".000Z", "Z")
                if it.get("video") and pa and pa.replace("Z", "+00:00") > NOW.isoformat() and pa not in have:
                    taken.append({"t": pa, "kind": kind})
                    have.add(pa)
    except Exception as e:
        log("own results reservations skipped:", e)
    keep = [x for x in st["taken"] if x["t"] > NOW.isoformat()]
    # 2026-11-18 watchdog: Doodle got NO video 17-19 Nov — new uploads were pushed to 19/20 Nov because local
    # st["taken"] still held future slots that YouTube does not have (phantom reservations). A local-only slot is
    # kept only while a browser-upload manifest for it still waits in cloud/browser_queue/<CH>/.
    try:
        bq_t = set()
        for mf in glob.glob(os.path.join(ROOT, "cloud", "browser_queue", CH, "*.json")):
            bq_t.add(json.load(open(mf)).get("publish_at"))
        dropped = [x for x in keep if x["t"] not in {y["t"] for y in taken} and x["t"] not in bq_t]
        if dropped:
            log("dropped phantom slot reservations (not on YouTube, not in browser_queue):", dropped[:10])
        keep = [x for x in keep if x not in dropped]
    except Exception as e:
        log("phantom-slot check skipped:", e)
    seen = {x["t"] for x in taken}
    st["taken"] = taken + [x for x in keep if x["t"] not in seen]
    st["titles"] = titles


def short_after(it, res):
    """A Short is scheduled after its pack's long (its description links it). 2026-12-12 watchdog: Max the Curious Cat
    makes longs only Mon/Wed/Fri (slot_weekdays) with longs booked a week ahead, so every Short followed its long and
    Sat/Sun/Tue/Thu got NO video at all (per_day short 3). If the long goes out more than 26 h from now, the Short takes
    the earliest free slot instead and links the channel (a scheduled long is still private)."""
    if it["kind"] != "short" or not (res.get("long") or {}).get("publish_at"):
        return None, False
    lt = dt.datetime.fromisoformat(res["long"]["publish_at"].replace("Z", "+00:00"))
    if lt > dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=26):
        return None, True
    return lt + dt.timedelta(minutes=20), False


def free_slot(st, kind, after=None):
    now = dt.datetime.now(dt.timezone.utc)  # NOW is the process start; a render takes hours, so it is stale here
    after = max(after or now, now + dt.timedelta(minutes=45))
    used = {x["t"] for x in st["taken"]}
    # 2026-11-09: one-off extra slots (e.g. owner wants more Shorts today) — "extra_slots": {"short": [ISO UTC, ...]}
    for iso in sorted(CFG.get("extra_slots", {}).get(kind, [])):
        try:
            t = dt.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        except ValueError:
            continue
        if t >= after and iso not in used:
            return iso
    day = after.date()
    # 2026-11-14 owner (Hollowmere): weekly plan, e.g. "slot_weekdays": {"short": [0, 2, 4, 6], "long": [1, 5]}
    # (Python weekday, 0 = Monday). A kind without a list keeps every day.
    wd = CFG.get("slot_weekdays", {}).get(kind)
    # 2026-12-11 watchdog: Calm Rain (weekly plan Mon/Thu longs) had 30 days fully booked and a finished video waiting —
    # worker showed stage "error: no free slot in 30 days" every run. Look 60 days ahead before giving up.
    for _ in range(60):
        if wd is not None and day.weekday() not in wd:
            day += dt.timedelta(days=1)
            continue
        for hm in sorted(CFG["slots"][kind]):
            h, m = map(int, hm.split(":"))
            t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=dt.timezone.utc)
            iso = t.strftime("%Y-%m-%dT%H:%M:%SZ")
            if t >= after and iso not in used:
                return iso
        day += dt.timedelta(days=1)
    raise RuntimeError("no free slot in 60 days")


def longs_ahead(st):
    return sum(1 for x in st["taken"] if x["kind"] == "long" and x["t"] > NOW.isoformat())


def browser_handoff(st):
    """API daily quota is full → move the still-pending videos to the browser-upload queue (owner, 2026-11-07:
    "brauzer bilan yuklagin"). Each video + thumb is pushed to its own throwaway orphan branch up-<CH>-<slug>
    (temporary host, GitHub), and a small manifest is written to cloud/browser_queue/<CH>/<slug>.json with
    everything a Claude-in-Chrome run needs (title, description, tags, publish slot, kids, category). The slot is
    reserved in st["taken"] so the API worker won't reuse it or over-produce; the browser task publishes it and
    deletes its branch + manifest. This keeps API as the fast primary and the browser as the no-limit overflow."""
    import tempfile
    REPO = "https://github.com/elkhabibullaev05-alt/ai-kids-video-agent"
    RAW = "https://raw.githubusercontent.com/elkhabibullaev05-alt/ai-kids-video-agent"
    bq = os.path.join(ROOT, "cloud", "browser_queue", CH)
    os.makedirs(bq, exist_ok=True)
    moved = 0
    while st["pending"]:
        it = st["pending"][0]
        if not it.get("file") or not os.path.exists(it["file"]):
            st["pending"].pop(0); save_state(st); continue
        res_f = os.path.join(RES, it["job"] + ".json")
        try:
            res = json.load(open(res_f)) if os.path.exists(res_f) else {}
        except Exception:  # 2026-12-23: an empty/broken results file must not stop every upload
            res = {}
        long_id = (res.get("long") or {}).get("video", "")
        after, far = short_after(it, res)
        desc = it["description"].replace("{LONG_URL}", f"https://youtu.be/{long_id}" if long_id and not far else f"https://www.youtube.com/channel/{CFG['id']}")
        when = free_slot(st, it["kind"], after)
        slug = re.sub(r"[^a-z0-9]+", "-", (CH + "-" + it["job"] + "-" + it["kind"]).lower()).strip("-")[:70]
        branch = "up-" + slug
        tmp = tempfile.mkdtemp()
        try:
            mp4n = slug + ".mp4"; shutil.copy(it["file"], os.path.join(tmp, mp4n)); thumbn = None
            if it.get("thumb") and os.path.exists(it["thumb"]):
                thumbn = slug + os.path.splitext(it["thumb"])[1]; shutil.copy(it["thumb"], os.path.join(tmp, thumbn))
            sh(["git", "init", "-q"], cwd=tmp)
            sh(["git", "checkout", "-q", "--orphan", branch], cwd=tmp)
            sh(["git", "add", "."], cwd=tmp)
            sh(["git", "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-qm", "upload " + slug], cwd=tmp)
            # same remote (and credentials) the worker already pushes main with; bare URL only as a fallback
            url = (git("remote", "get-url", "origin", check=False).stdout or "").strip() or REPO
            sh(["git", "push", "-q", "-f", url, branch], cwd=tmp, timeout=1800)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        man = {"ch": CH, "channel_id": CFG["id"], "job": it["job"], "kind": it["kind"], "title": it["title"],
               "description": desc, "tags": it.get("tags", []), "kids": CFG["kids"], "category": CFG.get("category", "1"),
               "synthetic": it.get("synthetic", False), "localizations": it.get("localizations"), "publish_at": when,
               "branch": branch, "mp4_url": f"{RAW}/{branch}/{mp4n}", "thumb_url": (f"{RAW}/{branch}/{thumbn}" if thumbn else None),
               "queued_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        json.dump(man, open(os.path.join(bq, slug + ".json"), "w"), ensure_ascii=False, indent=1)
        st["taken"].append({"t": when, "kind": it["kind"]})
        st["pending"].pop(0); save_state(st)
        if not any(p["job"] == it["job"] for p in st["pending"]):
            shutil.rmtree(os.path.join(WORK, it["job"]), ignore_errors=True)
        log("handed to browser upload:", it["kind"], it["job"], "->", branch, when); moved += 1
    if moved:
        status("browser_wait", made=moved)
        push(f"{moved} video(s) to browser upload (API quota full)", [RES, bq])
    return moved


def do_uploads(st):
    import youtube_up
    while st["pending"]:
        it = st["pending"][0]
        res_f = os.path.join(RES, it["job"] + ".json")
        try:
            res = json.load(open(res_f)) if os.path.exists(res_f) else {}
        except Exception:  # 2026-12-23: an empty/broken results file must not stop every upload
            res = {}
        long_id = (res.get("long") or {}).get("video", "")
        after, far = short_after(it, res)
        desc = it["description"].replace("{LONG_URL}", f"https://youtu.be/{long_id}" if long_id and not far else f"https://www.youtube.com/channel/{CFG['id']}")
        if it["kind"] == "short" and norm_title(it.get("title")) in uploaded_titles():
            # 2026-11-20 watchdog: Milo ep005/ep008 Shorts were uploaded twice (pack re-rendered after a rejected long),
            # e.g. "The Sky Turned Green…" on 11-18 and again 11-23. A Short whose title is already on the channel is skipped.
            log("skip duplicate Short (title already uploaded):", it.get("title"))
            st["pending"].pop(0); save_state(st)
            continue
        when = free_slot(st, it["kind"], after)
        if "gemini" not in it and os.path.exists(it["file"]) and not it.get("loop_seconds") and not CFG.get("no_rek"):
            # 2026-11-16 watchdog: Calm Rain's multi-hour long hit the 1800 s proxy-ffmpeg timeout here, the exception
            # failed the whole upload (status error "-y timed out after 1800 s", 16 Nov slot missed). Gemini is
            # advisory only: never let it block an upload, and skip no_rek (hours-long rain) channels.
            try:
                it["gemini"] = gemini_note(it["file"], it["title"], it["kind"])
            except Exception as e:
                it["gemini"] = {"error": str(e)[:200]}
            save_state(st)   # maker channels too (2026-11-12)
            log("gemini", it["kind"], (it["gemini"] or {}).get("score"))
        if it.get("loop_seconds") and os.path.exists(it["file"]) and os.path.getsize(it["file"]) > 3e9:
            # 2026-10-26: a 9 GB stream-copied 3 h loop timed out on the home connection → rebuild it at ~1.8 Mbit/s
            src = it.get("src") or os.path.join(ROOT, "cloud", "ready", CH, os.path.basename(it["file"]).rsplit("_", 1)[0] + ".mp4")
            if os.path.exists(src):
                small = it["file"][:-4] + "_unit.mp4"
                sh(["ffmpeg", "-y", "-v", "error", "-i", src, "-c:v", "libx264", "-preset", "medium", "-b:v", "1800k", "-maxrate", "1800k",
                    "-bufsize", "4M", "-g", "96", "-c:a", "aac", "-b:a", "128k", small], timeout=600)
                sh(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", small, "-t", str(it["loop_seconds"]), "-c", "copy",
                    "-movflags", "+faststart", it["file"]], timeout=3600)
                log("rebuilt smaller long:", it["file"], os.path.getsize(it["file"]) // 2**20, "MB")
        try:
            vid = youtube_up.upload(yt(), it["file"], it["title"], desc, it.get("tags", []), when, CFG["kids"],
                                    CFG.get("category", "1"), it.get("localizations"), it.get("thumb"),
                                    synthetic=it.get("synthetic", False))
        except youtube_up.Quota as e:
            log("quota used up, handing remaining to browser upload:", e)
            try:
                browser_handoff(st)
            except Exception as e2:
                log("browser handoff failed, will retry next run:", str(e2)[:200])
            return len(st["pending"]) == 0
        except Exception as e:  # network timeout etc.: let the other pending videos go first, retry this one next run
            if not it["job"].startswith("ready-") or len(st["pending"]) < 2 or it.get("_rotated"):
                raise
            log("upload failed, trying the others first:", it["job"], str(e)[:120])
            it["_rotated"] = True
            st["pending"].append(st["pending"].pop(0)); save_state(st)
            continue
        it.pop("_rotated", None)
        log("uploaded", it["kind"], vid, when, it["title"])
        st["taken"].append({"t": when, "kind": it["kind"]})
        entry = {"video": vid, "publish_at": when, "title": it["title"], "ball": it.get("ball"), "gemini": it.get("gemini")}
        if it["kind"] == "long":
            res["long"] = entry
        else:
            res.setdefault("shorts", []).append(entry)
        json.dump(res, open(res_f, "w"), indent=1, ensure_ascii=False)
        st["pending"].pop(0); save_state(st)
        if not any(p["job"] == it["job"] for p in st["pending"]):
            shutil.rmtree(os.path.join(WORK, it["job"]), ignore_errors=True)
            push(f"{it['job']} uploaded", [RES])
    return True


# ---------------------------------------------------------------- variety check
def words(job):
    return " ".join(b.get("say", "") for b in job["script"].get("beats", [])).lower()


def grams(t, n=5):
    w = re.findall(r"[a-z']+", t)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def similar(job, st):
    t = job["long"]["title"].lower()
    for old in st.get("titles", []) + [json.load(open(f))["long"]["title"] for f in glob.glob(os.path.join(DONE, "*.json"))[-150:]]:
        r = difflib.SequenceMatcher(None, t, old.lower()).ratio()
        if r > 0.78:
            return f"title too close to an old video ({r:.2f}): {old}"
    g = grams(words(job))
    for f in sorted(glob.glob(os.path.join(DONE, "*.json")))[-60:]:
        o = grams(words(json.load(open(f))))
        if g and o:
            j = len(g & o) / len(g | o)
            if j > 0.25:
                return f"dialogue repeats {os.path.basename(f)} ({j:.2f})"
    return None


# ---------------------------------------------------------------- production
def studio_title(t):
    """Studio AI 2026-10-29 (hollow): no episode number anywhere in the title — it reads as a series viewers
    missed the start of. The writer still adds "(Ep N)"; strip it here (2026-11-07). Other channels unchanged."""
    # 2026-11-13 owner-approved review: Dough Bros / Inspector Bolt Shorts with "(Ep 25)" got 0-16 views -> all channels
    if not t:
        return t
    t = re.sub(r"\s*\((?:Ep|EP|Episode)\.?\s*\d+\)", "", t)
    # 2026-11-14 owner (Hollowmere Ask Studio): no "| True Story Animated" / "| Creepy Story Animated" tail
    t = re.sub(r"\s*\|\s*(?:True|Creepy)\s+Stor(?:y|ies)\s+Animated\s*$", "", t, flags=re.I)
    return t.strip()


def rek(path, title, kind):
    p = sh([PY, os.path.join(ROOT, "tools", "rek_ball.py"), path, title, kind], check=False, timeout=1800)
    try:
        r = json.loads(p.stdout.strip().splitlines()[0])
        return r["ball"], "; ".join(r.get("muammo", [])[:3])
    except Exception:
        return 0, (p.stderr or "rek_ball error")[-300:]


GEM_Q = ("You are a harsh YouTube viewer and editor for a {kind} video titled '{title}'. Watch AND listen to the whole "
         "video. First line exactly 'SCORE: N/10'. Then 'FIXES:' and the 3 most important concrete fixes (with MM:SS) that "
         "would make it get millions of views: hook in the first 2 s, pacing, picture, sound/music, text, ending.")


def gemini_note(path, title, kind):
    """2026-11-12 owner: every channel works together with Gemini. Google's video model watches the finished file with
    sound (MIT watch skill, cloud/tools/watch) and gives a score + fixes; stored in results/<CH>/*.json for Claude.
    Advisory only (never blocks an upload); silently skipped when the owner's key file is missing."""
    kf = glob.glob("/mnt/c/Users/*/Documents/kanal_tokenlar/gemini.txt")
    if not kf:
        return None
    env = dict(os.environ, GEMINI_API_KEY=open(kf[0]).read().strip())
    # small proxy so the upload to Google is quick on the home link (longs: 480p, Shorts: 960p tall)
    px = os.path.join("/tmp", "gem_" + CH + "_" + os.path.basename(path))
    sh(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", "scale=-2:" + ("960" if kind == "short" else "480") + ",fps=24",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-c:a", "aac", "-b:a", "96k", px], check=False, timeout=1800)
    path = px if os.path.exists(px) else path
    try:
        for mdl in ("gemini-3.7-flash", "gemini-3.1-flash-lite", "gemini-3.5-flash"):   # 503 high demand -> next model
            env["WATCH_GEMINI_MODEL"] = mdl
            p = subprocess.run([PY, os.path.join(ROOT, "cloud", "tools", "watch", "scripts", "watch.py"), path, "--engine", "gemini",
                                "--question", GEM_Q.format(kind=kind, title=title)], capture_output=True, text=True, env=env, timeout=900)
            txt = (p.stdout or "").replace(env["GEMINI_API_KEY"], "***")
            if "(failed)" not in txt:
                break
        if path.startswith("/tmp/gem_"):
            os.remove(path)
    except Exception as e:
        return {"error": str(e)[:200]}
    if "(failed)" in txt:   # e.g. HTTP 503 high demand: keep going, note it
        return {"error": "gemini band (503), keyingi videoda qayta"}
    m = re.search(r"SCORE:\s*(\d+(?:\.\d+)?)\s*/\s*10", txt)
    fx = txt.split("FIXES:", 1)[1].strip()[:900] if "FIXES:" in txt else txt[-900:]
    return {"score": float(m.group(1)) if m else None, "fixes": fx}


def blender(args):
    cmd = [BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(ENG, "story.py"), "--", *args]
    p = sh(cmd, check=False, cwd=os.path.join(ROOT, CFG["dir"]))
    if p.returncode and shutil.which("xvfb-run"):
        p = sh(["xvfb-run", "-a", *cmd], check=False, cwd=os.path.join(ROOT, CFG["dir"]))
    if p.returncode:
        raise RuntimeError("blender: " + (p.stderr or p.stdout)[-800:])


MOVES = ("turn", "to", "to_home", "enter", "exit", "vanish", "spin")


def safe_thumb_beat(sb, tb):
    """Writer's thumb_beat unless the frame will be side-on/empty: a close-up beat with no turn/move/exit
    in it or the 3 beats before (2026-10-29/30 bolt thumbs showed Pip/Bolt side-on, no eyes). Else nearest such beat."""
    want = str(sb[tb].get("cam", "")) if 0 <= tb < len(sb) else ""
    want = want if want.startswith("close:") else ""

    def ok(i, cam=""):
        if not (0 <= i < len(sb)) or not str(sb[i].get("cam", "")).startswith(cam or "close:"):
            return False
        who = str(sb[i]["cam"]).split(":", 1)[1]
        for k in range(max(0, i - 3), i + 1):
            for a in sb[k].get("do", []) or []:
                if len(a) > 1 and a[0] in (who, "all") and str(a[1]).split(":")[0] in MOVES:
                    return False
        return True
    # 2026-11-07 (PLAN Max/Bolt: hero's face on the thumbnail): on maxcat/bolt prefer a clean close-up of the hero
    hero = {"maxcat": "close:max", "bolt": "close:bolt"}.get(CH, "")
    if hero and sb and not str(sb[tb].get("cam", "") if 0 <= tb < len(sb) else "").startswith(hero):
        for dist in range(0, len(sb)):
            for i in (tb - dist, tb + dist):
                if str((sb[i] if 0 <= i < len(sb) else {}).get("cam", "")) == hero and ok(i, hero):
                    return i
    if not sb or ok(tb):
        return tb
    for cam in ([want] if want else []) + [""]:
        for dist in range(1, len(sb)):
            for i in (tb - dist, tb + dist):
                if ok(i, cam):
                    return i
    return tb


def produce(job, jf):
    jid = job["id"]
    d = os.path.join(WORK, jid)
    os.makedirs(d, exist_ok=True)
    json.dump(job["script"], open(os.path.join(d, "script.json"), "w"), indent=1)
    status("voices", job=jid); push(f"{jid} started", [RES])
    if not os.path.exists(os.path.join(d, "timeline.json")):
        out = sh([PY, os.path.join(ENG, "voices.py"), os.path.join(d, "script.json"), d, "12"], cwd=os.path.join(ROOT, CFG["dir"])).stdout
        log((re.findall(r"TOTAL [\d.]+ s", out) or ["?"])[0])
    tl = json.load(open(os.path.join(d, "timeline.json")))
    # 2026-11-19 review: hollow 'pompeii-last-morning' was voiced to 1012 s (16:53) and uploaded, but the channels are
    # not phone-verified (YouTube max 15:00, owner rule 14:50) -> stop before rendering; the writer must shorten it.
    if tl["duration"] > CFG.get("max_long_seconds", 890) and not QUICK:
        return None, f"long too long: {tl['duration']:.0f} s > {CFG.get('max_long_seconds', 890)} s (channel not phone-verified, max 14:50)"
    status("render", job=jid, seconds=tl["duration"])
    rng = ["--range", "1-24"] if QUICK else []
    # 2026-11-11 owner: Full HD quality on every channel -> 1280 px EEVEE frames (was 854) upscaled to 1920x1080
    blender(["--tl", os.path.join(d, "timeline.json"), "--out", os.path.join(d, "frames"), "--res", str(CFG.get("render_res", 1280)), "--samples", "2", *rng])
    # 2026-12-27 review: bolt 'who-moved-bus-stop' (83 beats) and hollow 'boston-molasses-wave' (97 beats) were rejected
    # as "uzun video uchun qisqa (3 daqiqadan kam)" while the PC/WSL kept restarting mid-render: ffmpeg's f_%04d input
    # stops at the first missing or broken frame, so a gap made a 4-12 min story into a <3 min video and a good script
    # was thrown away. Check the frames first; drop broken ones and raise (the job is kept, the render resumes).
    if not QUICK:
        want = int(tl["duration"] * 12) - 1
        fdir = os.path.join(d, "frames")
        broken = [p for p in glob.glob(os.path.join(fdir, "f_*.png")) if os.path.getsize(p) < 1024]
        for p in broken:
            os.remove(p)
        have = {int(m.group(1)) for m in (re.match(r"f_(\d+)\.png$", os.path.basename(p))
                                          for p in glob.glob(os.path.join(fdir, "f_*.png"))) if m}
        first_gap = next((i for i in range(1, want + 1) if i not in have), None)
        if broken or first_gap is not None:
            raise RuntimeError(f"render incomplete: {len(have)}/{want} frames, first gap at {first_gap}, "
                               f"{len(broken)} broken removed (resume)")
    status("assemble", job=jid)
    sh([PY, os.path.join(ENG, "soundtrack.py"), d])
    long_mp4 = os.path.join(d, "long.mp4")
    env_res = ["1280", "720"] if QUICK else []
    sh(["bash", os.path.join(ENG, "assemble_long.sh"), d, long_mp4, *env_res], timeout=4 * 3600)
    frames = sorted(glob.glob(os.path.join(d, "frames", "f_*.png")))
    beats = tl["beats"]
    tb = job["long"].get("thumb_beat", len(beats) // 2)
    if CFG.get("engine", "none") != "none":  # bolt: cars have a face only on the front; 2026-11-09 hollow wide-shot thumb (tiny figures) → prefer a clean close-up on every 3D channel
        tb = safe_thumb_beat(job["script"].get("beats", []), tb)
    fi = min(len(frames) - 1, int((beats[min(tb, len(beats) - 1)]["start"] + 0.8) * 12))
    thumb = os.path.join(d, "thumb.jpg")
    sh([PY, os.path.join(ENG, "thumb.py"), frames[max(fi, 0)], thumb, job["long"].get("thumb_text", "WATCH THIS"),
        "--color", CFG.get("thumb_color", "ffd21e")])
    status("check", job=jid)
    items = []
    ball, why = rek(long_mp4, job["long"]["title"], "long")
    log("rek long", ball, why)
    if ball < GATE and not QUICK:
        return None, f"long rek-ball {ball}: {why}"
    L = job["long"]
    L["title"] = studio_title(L["title"])
    gem = gemini_note(long_mp4, L["title"], "long")
    log("gemini long", (gem or {}).get("score"))
    items.append(dict(job=jid, kind="long", file=long_mp4, title=L["title"], description=L["description"], tags=L.get("tags", []),
                      localizations=L.get("localizations"), thumb=thumb, ball=ball, gemini=gem))
    for n, s in enumerate(job.get("shorts", []), 1):
        b = beats[min(s.get("beat", 0), len(beats) - 1)]
        start = max(0.0, b["start"] - 0.3)
        dur = min(float(s.get("dur", 30)), max(8.0, tl["duration"] - start - 0.5))
        out = os.path.join(d, f"s{n}.mp4")
        sh([PY, os.path.join(ROOT, "tools", "make_short.py"), long_mp4, out, "--start", f"{start:.2f}", "--dur", f"{dur:.1f}",
            "--top", s.get("top", ""), "--bottom", s.get("bottom", "Full episode on the channel")], timeout=3600)
        sb, swhy = rek(out, s["title"], "short")
        if sb < GATE and not QUICK:
            p = sh([PY, os.path.join(ROOT, "tools", "rek_ball.py"), out, s["title"], "short", "--kuchaytir"], check=False, timeout=1800)
            alt = out[:-4] + "_d.mp4"
            try:
                sb2 = json.loads(p.stdout.strip().splitlines()[0])["ball"]
            except Exception:
                sb2 = 0
            if sb2 >= GATE and os.path.exists(alt):
                out, sb = alt, sb2
        log(f"rek short {n}", sb, swhy)
        if sb < GATE and not QUICK:
            continue
        items.append(dict(job=jid, kind="short", file=out, title=studio_title(s["title"]), description=s["description"], tags=s.get("tags", []),
                          localizations=s.get("localizations"), ball=sb, gemini=gemini_note(out, s["title"], "short")))
    return items, None


def small_thumb(src, dst):
    try:
        from PIL import Image
        im = Image.open(src); im.thumbnail((480, 270)); im.save(dst, quality=80)
    except Exception:
        pass


def unpublish_wrong():
    """channels.json "unpublish": [video ids] → make them private (e.g. kids videos that landed on a teen channel, 2026-10-29).
    Done ids are kept in results/<CH>/unpublished.json. Needs a token with youtube.force-ssl (cloud/auth.py since 2026-10-29)."""
    ids = list(CFG.get("unpublish") or [])
    cut = CFG.get("unpublish_before")  # 2026-11-13 owner: "hide the old videos" when a channel is repurposed
    if cut:
        try:
            y = yt(); up = "UU" + CFG["id"][2:]
            req = y.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50)
            while req is not None:
                r = req.execute()
                ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])
                        if i["contentDetails"].get("videoPublishedAt", "9") < cut]
                req = y.playlistItems().list_next(req, r)
        except Exception as e:
            log("unpublish_before list failed:", str(e)[:160])
    if not ids:
        return
    import youtube_up
    f = os.path.join(RES, "unpublished.json")
    done = json.load(open(f)) if os.path.exists(f) else {}
    todo = [v for v in ids if v not in done]
    if not todo:
        return
    for v in todo:
        try:
            done[v] = youtube_up.make_private(yt(), v) + " " + NOW.isoformat(timespec="minutes")
            log("made private:", v, done[v])
        except Exception as e:
            log("could not make private (re-run cloud/auth.py for this channel — the token needs youtube.force-ssl):", v, str(e)[:160])
    json.dump(done, open(f, "w"), indent=1)
    push("unpublish wrong videos", [RES])


def take_ready(st):
    """Ready-made videos (AI clips assembled by Claude): cloud/ready/<CH>/<name>.json + the mp4 next to it.
    {"file": "<name>.mp4", "kind": "short"|"long", "title", "description", "tags": [], "synthetic": true}
    The json moves to cloud/ready/<CH>/done/ once it is in the upload list (2026-10-26)."""
    rd = os.path.join(ROOT, "cloud", "ready", CH)
    added = 0
    for jf in sorted(glob.glob(os.path.join(rd, "*.json"))):
        try:
            it = json.load(open(jf))
            name = os.path.splitext(os.path.basename(jf))[0]
            if it.get("url"):  # big files live on the "media" branch, not on main (keeps git pull fast)
                os.makedirs(os.path.join(HOME, "dl"), exist_ok=True)
                it["file"] = os.path.join(HOME, "dl", os.path.basename(it["url"]))
                if not os.path.exists(it["file"]):
                    sh(["curl", "-fsSL", "-o", it["file"], it["url"]], timeout=1800)
            else:
                it["file"] = os.path.join(rd, it["file"])
            if it.get("thumb_url"):  # custom thumbnail hosted next to the video (2026-10-29)
                th = os.path.join(HOME, "dl", os.path.basename(it["thumb_url"]))
                os.makedirs(os.path.dirname(th), exist_ok=True)
                if not os.path.exists(th):
                    try:
                        sh(["curl", "-fsSL", "-o", th, it["thumb_url"]], timeout=300)
                    except Exception as e:
                        log("thumb download failed", e)
                if os.path.exists(th):
                    it["thumb"] = th
            if not os.path.exists(it["file"]):
                continue
            keep = os.path.join(HOME, "ready"); os.makedirs(keep, exist_ok=True)
            dst = os.path.join(keep, os.path.basename(it["file"]))
            if it.get("loop_seconds"):  # e.g. a seamless 4 s rain unit → 3 h video, stream copy, takes seconds
                dst = os.path.splitext(dst)[0] + f"_{int(it['loop_seconds'])}s.mp4"
                unit = it["file"]
                if it.get("unit_bitrate"):  # re-encode the short unit once at a lower bitrate → 3 h file stays ~2–3 GB
                    small = os.path.splitext(dst)[0] + "_unit.mp4"
                    sh(["ffmpeg", "-y", "-v", "error", "-i", unit, "-c:v", "libx264", "-preset", "medium", "-b:v", it["unit_bitrate"],
                        "-maxrate", it["unit_bitrate"], "-bufsize", "4M", "-g", "96", "-c:a", "aac", "-b:a", "128k", small], timeout=600)
                    unit = small
                sh(["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-i", unit, "-t", str(it["loop_seconds"]),
                    "-c", "copy", "-movflags", "+faststart", dst], timeout=3600)
            else:
                shutil.copy(it["file"], dst)
            it["file"] = dst
            it.update(job="ready-" + name, kind=it.get("kind", "short"))
            st["pending"].append(it); added += 1
            os.makedirs(os.path.join(rd, "done"), exist_ok=True)
            os.replace(jf, os.path.join(rd, "done", os.path.basename(jf)))
            log("ready video queued for upload:", name)
        except Exception as e:
            log("bad ready file", jf, e)
    if added:
        save_state(st); push(f"{added} ready video(s) queued", [rd])
    return added


def ahead(st, kind):
    return sum(1 for x in st["taken"] if x["kind"] == kind and x["t"] > dt.datetime.now(dt.timezone.utc).isoformat())


def norm_title(t):
    t = (t or "").lower().replace("#shorts", "")
    return " ".join("".join(c if c.isalnum() else " " for c in t).split())


def recent_own_titles(n=40):
    """2026-11-20 review: newest-first titles of our own uploads (results/<CH>/*.json, by publish_at). Scheduled private
    videos are often missing from the YouTube uploads playlist (see sync_from_youtube), so the makers' "template used
    recently?" checks never saw the last day of Shorts -> Funny Rank used 'Top 5 … #1 Hurts' 3x on 11-19."""
    rows = []
    for f in glob.glob(os.path.join(RES, "*.json")):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        its = ([d["long"]] if isinstance(d.get("long"), dict) else []) + [x for x in (d.get("shorts") or []) if isinstance(x, dict)]
        rows += [(x.get("publish_at") or "", x["title"]) for x in its if x.get("video") and x.get("title")]
    return [t for _, t in sorted(rows, reverse=True)[:n]]


def uploaded_titles():
    """Titles already uploaded on this channel (cloud/results/<CH>/*.json long + shorts)."""
    seen = set()
    for f in glob.glob(os.path.join(RES, "*.json")):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        its = ([d["long"]] if isinstance(d.get("long"), dict) else []) + [x for x in (d.get("shorts") or []) if isinstance(x, dict)]
        seen.update(norm_title(x.get("title")) for x in its if x.get("video"))
    return seen


def run_maker(st):
    """2026-11-06 — "maker" channels (funny, money, ufc, roblox, sleep): a channel script makes finished videos itself.
    cloud/makers/<ch>.py --out DIR --home HOME --repo ROOT --titles FILE  writes DIR/<name>.mp4 + DIR/<name>.json
    {"file", "kind": "short"|"long", "title", "description", "tags", "thumb"?, "localizations"?, "synthetic"?,
     "pack"?: same value on a long and its Shorts (their description's {LONG_URL} then links the long),
     "queue_file"?: repo-relative path of the script it used (moved to cloud/done/<ch>/ once taken)}.
    Every file passes the rek-ball gate (>= 85) before it joins the upload list. Two days of slots stay filled."""
    pd = CFG["per_day"]
    want_s, want_l = pd.get("short", 0) * 2, pd.get("long", 0) * 2

    def gap(kind):  # 2026-11-18 watchdog: enough "ahead" in total, but nothing in the next 26 h -> make one now
        if not pd.get(kind, 0):
            return False
        now = dt.datetime.now(dt.timezone.utc)
        soon = (now + dt.timedelta(hours=26)).isoformat()
        if any(x["kind"] == kind and now.isoformat() < x["t"] <= soon for x in st["taken"]):
            return False
        # 2026-12-12 review: Calm Rain (longs only Mon/Thu via slot_weekdays) has no long in most 26 h windows, so this
        # said "gap" every run and the maker made a 3-8 h long every ~2 h (scheduled out to Feb 2027). Only a real free
        # slot within 26 h is a gap.
        try:
            t = dt.datetime.strptime(free_slot(st, kind), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        except Exception:
            return False
        return t <= now + dt.timedelta(hours=26)
    need_l = ahead(st, "long") < want_l or gap("long")
    need_s = ahead(st, "short") < want_s or gap("short")
    if len(st["pending"]) > 2 or not (need_l or need_s):
        status("idle", ahead=ahead(st, "short") + ahead(st, "long")); push("idle", [RES]); return
    out = os.path.join(HOME, "made")
    os.makedirs(out, exist_ok=True)
    # 2026-12-14 watchdog: Physics Rank (money) maker found no CC BY clips and was retried every 20 min with 8 searches
    # each (~800 API units per try) while 9 Shorts were already scheduled -> quota burnt for nothing (funny sat in
    # quota_wait). After a failed make, wait 2 h before the next try as long as a full day is still booked and the next
    # 26 h have no gap.
    ff = os.path.join(HOME, "maker_fail.txt")
    try:
        last_fail = float(open(ff).read().strip())
    except Exception:
        last_fail = 0
    full_day = ahead(st, "short") >= pd.get("short", 0) and ahead(st, "long") >= pd.get("long", 0)
    if time.time() - last_fail < 2 * 3600 and full_day and not gap("short") and not gap("long"):
        status("idle", ahead=ahead(st, "short") + ahead(st, "long"), note="maker failed recently; retry after 2 h")
        push("idle", [RES]); return
    if not glob.glob(os.path.join(out, "*.json")):
        tf = os.path.join(HOME, "titles.json")
        own = recent_own_titles()
        yt_t = [t for t in st.get("titles", []) if t not in set(own)]
        json.dump(own + yt_t, open(tf, "w"))  # newest first: our scheduled uploads, then the YouTube uploads list
        status("render"); push("making", [RES])
        p = sh([PY, os.path.join(ROOT, CFG["maker"]), "--out", out, "--home", HOME, "--repo", ROOT, "--titles", tf,
                "--need-long", str(int(need_l)), "--need-short", str(int(need_s))],
               check=False, timeout=5 * 3600)
        log((p.stdout or "")[-1500:])
        if p.returncode == 3:  # maker: nothing to make right now (e.g. no new script in the queue)
            status("queue_empty", ahead=ahead(st, "short") + ahead(st, "long")); push("queue empty", [RES]); return
        if p.returncode:
            try:
                open(ff, "w").write(str(time.time()))
            except Exception:
                pass
            raise RuntimeError("maker failed: " + (p.stderr or p.stdout)[-600:])
    status("check")
    moved, added = [], 0
    for jf in sorted(glob.glob(os.path.join(out, "*.json"))):
        # 2026-12-23 watchdog: Funny Rank sat in "error: Expecting value: line 1 column 1" every 20 min from ~09:30 UTC
        # (no new Shorts made): a maker run died while writing made/<name>.json, the empty file stayed, the maker was
        # never started again. A broken made file is moved to made/bad/ and the maker runs again next time.
        try:
            it = json.load(open(jf))
            if not isinstance(it, dict) or not it.get("file") or not os.path.exists(os.path.join(out, os.path.basename(it["file"]))):
                raise ValueError("no video file next to it")
        except Exception as e:
            bad = os.path.join(out, "bad"); os.makedirs(bad, exist_ok=True)
            os.replace(jf, os.path.join(bad, os.path.basename(jf) + "." + str(int(time.time()))))
            log("broken made file moved to made/bad:", os.path.basename(jf), str(e)[:160])
            continue
        it["file"] = os.path.join(out, os.path.basename(it["file"]))
        if it.get("thumb"):
            it["thumb"] = os.path.join(out, os.path.basename(it["thumb"]))
        name = os.path.splitext(os.path.basename(jf))[0]
        if CFG.get("no_rek"):  # Calm Rain: still, quiet rain loops by design — the retention gate does not apply
            ball, why = 100, "no_rek channel"
        else:
            ball, why = rek(it["file"], it["title"], it.get("kind", "short"))
        log("rek", name, ball, why)
        if ball < GATE:
            os.makedirs(REJ, exist_ok=True)
            json.dump({"reason": f"rek-ball {ball}: {why}", "title": it["title"], "time": NOW.isoformat()},
                      open(os.path.join(REJ, name + ".reason.json"), "w"), ensure_ascii=False)
            os.remove(jf); moved.append(REJ)
            continue
        keep = os.path.join(HOME, "ready"); os.makedirs(keep, exist_ok=True)
        dst = os.path.join(keep, os.path.basename(it["file"])); shutil.move(it["file"], dst); it["file"] = dst
        if it.get("thumb") and os.path.exists(it["thumb"]):
            th = os.path.join(keep, os.path.basename(it["thumb"])); shutil.move(it["thumb"], th); it["thumb"] = th
        if norm_title(it["title"]) in uploaded_titles():
            # 2026-11-19 review: milo ep008 Shorts were uploaded twice (11-18 and again 11-23/24) after the long was
            # rejected and the episode was made again; 11-17 the same happened. Never upload a title already in results.
            log("skip, already uploaded:", it["title"])
            qf = it.get("queue_file")
            if qf and os.path.exists(os.path.join(ROOT, qf)):
                os.makedirs(DONE, exist_ok=True)
                os.replace(os.path.join(ROOT, qf), os.path.join(DONE, os.path.basename(qf))); moved += [Q, DONE]
            os.remove(jf)
            continue
        qf = it.pop("queue_file", None)
        if qf and os.path.exists(os.path.join(ROOT, qf)):
            os.replace(os.path.join(ROOT, qf), os.path.join(DONE, os.path.basename(qf))); moved += [Q, DONE]
        it.update(job=it.pop("pack", None) or name, kind=it.get("kind", "short"), ball=ball)
        st["pending"].append(it); added += 1
        os.remove(jf)
    save_state(st)
    status("upload", made=added); push(f"{added} video(s) made", [RES] + moved)
    if not do_uploads(st):
        status("quota_wait"); push("quota wait", [RES]); return
    status("ok", ahead=ahead(st, "short") + ahead(st, "long")); push("done", [RES])


def main():
    pull()
    st = load_state()
    if QUICK:
        jobs = sorted(glob.glob(os.path.join(ROOT, "cloud", "test_job.json")))
        items, err = produce(json.load(open(jobs[0])), jobs[0])
        log("QUICK result:", err or [(i["kind"], i["file"], i["ball"]) for i in items])
        return
    if CFG.get("stopped"):  # channel's worker switched off by the owner (roblox Blocky Quest, 2026-10-29)
        status("ok", note="stopped: " + str(CFG["stopped"])[:200]); push("worker stopped", [RES]); return
    unpublish_wrong()
    status("sync")
    sync_from_youtube(st); save_state(st)
    if not do_uploads(st):
        status("quota_wait"); push("quota wait", [RES]); return
    if take_ready(st) and not do_uploads(st):
        status("quota_wait"); push("quota wait", [RES]); return
    if CFG.get("maker"):  # 2026-11-06: channels whose old PC agent was lost with the old laptop
        run_maker(st); return
    if CFG.get("ready_only"):
        status("ok"); push("ready-only run", [RES]); return
    if len(st["pending"]) > 2:
        return
    need = CFG["per_day"]["long"] * 2  # keep two days of long videos scheduled

    def long_gap():  # 2026-11-20 watchdog: maxcat had 2 longs "ahead" (11-23, 11-24) but none on 11-20..22 ->
        # 1 video in 24 h instead of 3. If the next free long slot is within 26 h, make a video now.
        if not CFG["per_day"].get("long", 0):
            return False
        try:
            t = dt.datetime.strptime(free_slot(st, "long"), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        except Exception:
            return False
        # 2026-11-20 21:15 watchdog: hollow had longs on 11-21 and 11-24 ("2 ahead" = need) but 11-22/23 empty and
        # 2 stories waiting in its queue -> 0 videos in 24 h. 26 h only saw tomorrow; look across the 2-day window
        # the "need" rule promises (50 h), so every empty long slot of the next two days gets filled in time.
        return t <= dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=50)

    def short_gap():  # 2026-11-21 daily watchdog: hollow got 0 videos in 24 h — Fri 20 Nov Short slot stayed empty
        # (its weekly plan has Shorts Mon/Wed/Fri/Sun) because this pipeline only looked at longs; the Shorts come from
        # the same render, so a free Short slot in the next 30 h also means "make the next story now".
        if not CFG["per_day"].get("short", 0):
            return False
        try:
            t = dt.datetime.strptime(free_slot(st, "short"), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
        except Exception:
            return False
        return t <= dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=30)
    if longs_ahead(st) >= need and not long_gap() and not short_gap():
        # 2026-11-20 review: idle 3D channels never pushed status.json, so hollow/maxcat looked "stuck" for 25 h
        status("idle", ahead=longs_ahead(st)); push("idle", [RES]); return
    jobs = sorted(glob.glob(os.path.join(Q, "*.json")))
    if not jobs:
        status("queue_empty", ahead=longs_ahead(st)); push("queue empty", [RES]); return
    jf = jobs[0]
    try:
        job = json.load(open(jf))
        job.setdefault("id", os.path.splitext(os.path.basename(jf))[0])
        bad = similar(job, st)
    except Exception as e:
        job, bad = {"id": os.path.basename(jf)}, f"bad job file: {e}"
    if bad:
        log("REJECT", bad)
        os.replace(jf, os.path.join(REJ, os.path.basename(jf)))
        json.dump({"reason": bad, "time": NOW.isoformat()}, open(os.path.join(REJ, job["id"] + ".reason.json"), "w"))
        status("rejected", job=job["id"], reason=bad); push(f"{job['id']} rejected", [Q, REJ, RES]); return
    try:
        items, err = produce(job, jf)
    except Exception as e:
        err = f"error: {e}"
        log(traceback.format_exc())
        items = None
        fails = st.setdefault("fails", {}); fails[job["id"]] = fails.get(job["id"], 0) + 1; save_state(st)
        if fails[job["id"]] < 3:  # keep the job, the render is resumable
            status("error", job=job["id"], error=str(e)[-500:]); push(f"{job['id']} error", [RES]); return
    if items is None:
        os.replace(jf, os.path.join(REJ, os.path.basename(jf)))
        json.dump({"reason": err, "time": NOW.isoformat()}, open(os.path.join(REJ, job["id"] + ".reason.json"), "w"))
        shutil.rmtree(os.path.join(WORK, job["id"]), ignore_errors=True)
        status("rejected", job=job["id"], reason=err); push(f"{job['id']} rejected", [Q, REJ, RES]); return
    tl = json.load(open(os.path.join(WORK, job["id"], "timeline.json")))
    json.dump({"id": job["id"], "finished": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "seconds": tl["duration"], "place": job["script"].get("set", {}).get("place"),
               "long": None, "shorts": []}, open(os.path.join(RES, job["id"] + ".json"), "w"), indent=1)
    small_thumb(os.path.join(WORK, job["id"], "thumb.jpg"), os.path.join(RES, job["id"] + ".jpg"))
    os.replace(jf, os.path.join(DONE, os.path.basename(jf)))
    st["pending"] += items; save_state(st)
    status("upload", job=job["id"])
    push(f"{job['id']} rendered", [Q, DONE, RES])
    do_uploads(st)
    status("ok", ahead=longs_ahead(st)); push(f"{job['id']} done", [RES])


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        if e.code not in (None, 0):  # e.g. "no token for …" — make it visible in status.json (2026-10-20)
            try:
                if str(e.code).startswith(NET_PREFIX):  # network down: not the token's fault, next run retries
                    status("net_wait", error=str(e.code)[-500:]); push("net wait", [RES])
                else:
                    status("error", error=str(e.code)[-500:]); push("error", [RES])
            except Exception:
                pass
        raise
    except Exception as e:
        log(traceback.format_exc())
        try:
            # 2026-12-23 watchdog: "Expecting value: line 1 column 1" alone did not say which file/line failed
            tb = [f for f in traceback.extract_tb(e.__traceback__) if "/cloud/" in f.filename.replace("\\", "/")] or \
                traceback.extract_tb(e.__traceback__)
            where = f" @ {os.path.basename(tb[-1].filename)}:{tb[-1].lineno} {tb[-1].name}" if tb else ""
            status("error", error=(str(e)[-440:] + where)); push("error", [RES])
        except Exception:
            pass
        sys.exit(1)

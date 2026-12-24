#!/usr/bin/env bash
# Windows PC (WSL) mode: one Windows scheduled task starts this every 20 min.
# Starts channel workers, at most KANAL_PAR at once (one PC, several Blender renders slow each other down),
# then waits so WSL stays alive while they work.
# 2026-10-20: fair turns — the channel that waited longest goes first (before, maxcat+doughbros always took
# both slots and hollow/bolt never ran). A channel without its own token still runs: worker.py picks the
# token whose channel id matches from any ~/kanal/*/token.json and reports "no token" in its status if none.
cd /opt/kanal/repo || exit 1
# 2026-11-08 owner: no internet -> start nothing and wait; this task runs again every 20 min, so work resumes
# by itself as soon as the internet is back (uploads already in progress pause and continue, see youtube_up.py).
if ! timeout 15 bash -c 'exec 3<>/dev/tcp/www.googleapis.com/443' 2>/dev/null && \
   ! timeout 15 bash -c 'exec 3<>/dev/tcp/github.com/443' 2>/dev/null; then
  mkdir -p /root/kanal; echo "$(date -u) internet yo'q - kutilmoqda" >> /root/kanal/offline.log; exit 0
fi
# 2026-12-19 watchdog: the worker stopped on 16 Dec because the laptop's C: drive filled up (WSL's disk lives on C:
# and render work folders were never removed). Once a day delete render work folders untouched for 3+ days
# (finished or abandoned jobs; a job still queued just re-renders) and old /tmp files.
# 2026-12-20 watchdog: moved BEFORE git pull (a full disk also breaks the pull, so the fix could never arrive) and
# also runs at once whenever less than 3 GB is free (then folders untouched for 1+ day go too).
FREE_KB=$(df -Pk / 2>/dev/null | awk 'NR==2{print $4}')
if [ "$(cat /root/kanal/.clean_day 2>/dev/null)" != "$(date -u +%F)" ] || [ "${FREE_KB:-9999999}" -lt 3000000 ]; then
  AGE=3; [ "${FREE_KB:-9999999}" -lt 3000000 ] && AGE=1
  # 2026-12-24 watchdog: the old test (-mtime on the job folder itself) also hit renders IN PROGRESS: Blender writes
  # into work/<job>/frames, so work/<job> keeps its creation time. Dough Bros 'dads-dumplings' (started 12-15) lost
  # its frames on 12-23 and had to start over. Now a folder goes only if NO file inside changed for AGE days and its
  # job is no longer waiting in cloud/queue/<ch> (a queued job keeps its frames unless the disk is nearly full).
  for wd in /root/kanal/*/work/*/; do
    [ -d "$wd" ] || continue; wd=${wd%/}; jb=$(basename "$wd"); chd=$(basename "$(dirname "$(dirname "$wd")")")
    [ -n "$(find "$wd" -newermt "-$AGE days" -print -quit 2>/dev/null)" ] && continue
    [ "$AGE" -gt 1 ] && ls cloud/queue/$chd/$jb.json >/dev/null 2>&1 && continue
    rm -rf "$wd" && echo "$(date -u) removed $wd" >> /root/kanal/clean.log
  done
  find /tmp -mindepth 1 -maxdepth 1 -mtime +$((AGE-1)) \( -name '*.mp4' -o -name '*.wav' -o -name '*.png' -o -name 'tmp*' -o -name 'kanal_res' \) -exec rm -rf {} + 2>/dev/null
  mkdir -p /root/kanal && date -u +%F > /root/kanal/.clean_day && echo "$(date -u) cleaned (age $AGE), free: $(df -h / | awk 'NR==2{print $4}')" >> /root/kanal/clean.log
fi
# 2026-11-06: owner can pause all channel work (e.g. so a big game download gets the whole internet):
# cloud/pause_until holds an ISO UTC time; until then nothing starts. Pulled here so a pause pushed from outside arrives.
# 2026-12-16 watchdog: a stale .git/refs/heads/main.lock blocked every pull/commit for 14 h -> clear old git locks first
pgrep -x git >/dev/null 2>&1 || find .git -maxdepth 5 -name '*.lock' -mmin +15 -delete 2>/dev/null
GIT_TERMINAL_PROMPT=0 timeout 120 git pull -q --rebase --autostash 2>/dev/null
# 2026-11-08: un-stick git + push waiting status + report to Documents\kanal_holat.txt (at most every 20 min)
[ -f cloud/pc_git_heal.sh ] && timeout 400 bash cloud/pc_git_heal.sh
if [ -f cloud/pause_until ] && [ "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \< "$(head -c 20 cloud/pause_until)" ]; then
  echo "$(date -u) paused until $(cat cloud/pause_until)" >> /root/kanal/pause.log; exit 0
fi
# makers need extra tools (yt-dlp …) — installed once per change of cloud/makers/setup.sh
if [ -f cloud/makers/setup.sh ] && ! cmp -s cloud/makers/setup.sh /root/kanal/.makers_setup 2>/dev/null; then
  bash cloud/makers/setup.sh >> /root/kanal/makers_setup.log 2>&1 && mkdir -p /root/kanal && cp cloud/makers/setup.sh /root/kanal/.makers_setup
fi
# 2026-11-09 watchdog: funny (Funny Rank) failed every run since 8 Nov ("no Short made"); yt-dlp breaks whenever
# YouTube changes and setup.sh only ran once. Keep yt-dlp fresh: upgrade at most once a day.
if [ "$(cat /root/kanal/.ytdlp_day 2>/dev/null)" != "$(date -u +%F)" ]; then
  timeout 300 pip install --break-system-packages -q -U "yt-dlp[default]" >> /root/kanal/makers_setup.log 2>&1 && \
    date -u +%F > /root/kanal/.ytdlp_day
fi
PAR=${KANAL_PAR:-3}  # 2026-11-06: 10 channels now (makers are mostly ffmpeg, lighter than Blender)
# 2026-11-09: while the owner plays a game (Call of Duty etc.) the laptop runs out of memory and Windows kills WSL
# mid-render (jobs restarted every 20 min, git objects left empty). During a game: only 1 channel at a time.
if /mnt/c/Windows/System32/tasklist.exe /NH 2>/dev/null | grep -qiE '^(cod\.exe|sp[0-9]+-cod|mp[0-9]+-cod|cod[0-9]+|FortniteClient|RobloxPlayerBeta|NFS|BeamNG)'; then
  PAR=1; echo "$(date -u) game running -> PAR=1" >> /root/kanal/game.log
fi
TOK=$(ls -d /mnt/c/Users/*/Documents/kanal_tokenlar 2>/dev/null | head -1)
CHS="maxcat doughbros hollow bolt roblox funny money ufc sleep doodle milo"  # 2026-11-15 owner: Doodle Desk joins the laptop pipeline (maker, own token)  # 2026-11-06 owner: grind paused for now (no token, not needed yet); funny money ufc sleep + roblox rebuilt as makers (cloud/makers/) after the old laptop died.
# 2026-10-27: sleep (Calm Rain) removed — owner wants it back to its own real-rain agent (sleeptube), no AI videos
# 2026-11-05: stories Claude writes on the PC (Documents\kanal_navbat\<ch>\*.json) go into the queue
NAV=$(ls -d /mnt/c/Users/*/Documents/kanal_navbat 2>/dev/null | head -1)
if [ -n "$NAV" ] && ls "$NAV"/*/*.json >/dev/null 2>&1; then
  ( flock 9
    for f in "$NAV"/*/*.json; do
      case "$f" in */gameplay/*) continue;; esac  # 2026-11-17: gameplay jobs belong to auto_gameplay.py, not the story queue
      ch=$(basename "$(dirname "$f")"); mkdir -p cloud/queue/$ch
      python3 -c "import json,sys;json.load(open(sys.argv[1]))" "$f" && mv -f "$f" cloud/queue/$ch/ || mv -f "$f" "$f.bad"
    done
    git add -A cloud/queue
    git -c user.name=kanal-worker -c user.email=worker@kanal.local commit -qm "[pc] stories from kanal_navbat" && \
      (GIT_TERMINAL_PROMPT=0 git push -q origin HEAD:main || (git pull -q --rebase && git push -q origin HEAD:main))
  ) 9>/tmp/kanal-git.lock
fi
# 2026-11-09: two separate slot pools. Before, the 3D Blender channels (hours per episode) held all 3 slots and the
# light ffmpeg "maker" channels (funny = 12 Shorts/day, money, ufc, sleep, roblox) waited for hours -> Funny Rank starved.
MAKERS="funny money ufc sleep roblox doodle milo"
TOP="funny money roblox"  # 2026-11-15 owner: top channels by views get the light slots first (MW4 has its own uploader below)
# 2026-12-25 watchdog: WSL died every time TWO Blender renders ran at once (12-24: Dough Bros rendered alone 17:11-17:51
# fine, Max started 17:50 -> both stopped 17:51, WSL rebooted; 15:31-17:09 both started each pass and died before frame 1,
# WSL rebooted every 20 min). Dough Bros has published nothing since 12-17. One 3D render at a time until memory is proven.
PAR3D=${KANAL_PAR3D:-1}; PARMK=${KANAL_PARMK:-6}  # 2026-11-09: all 5 light makers at once — idle ones exit in seconds; with 2 slots Funny waited behind idle channels
[ "$PAR" = "1" ] && { PAR3D=1; PARMK=4; }  # 2026-11-17: 3 -> 4 (TOP alone filled 3; light ffmpeg makers)   # a game is running: one 3D render, light makers still run
for ch in $CHS; do
  mkdir -p /root/kanal/$ch
  [ -n "$TOK" ] && [ -s "$TOK/token_$ch.json" ] && cp -f "$TOK/token_$ch.json" /root/kanal/$ch/token.json
done
# 2026-11-16 watchdog: funny, money and roblox stopped reporting at 17:50 UTC on 15 Nov while the other makers kept
# running every 20 min -> their channel locks stayed held for 13 h (a leftover child process kept the lock file open
# after "timeout 5h" ended the worker), so start_pool counted them as "running" and never started them again.
# A real run lasts at most 5 h: if a lock is still held 6 h after that channel's last start, kill whatever holds it.
unstick_locks() {
  local ch lf st pid
  for ch in $CHS; do
    lf=/tmp/kanal-$ch.lock; [ -e "$lf" ] || continue
    flock -n "$lf" -c true && continue                      # free -> nothing to do
    st=$(cat /root/kanal/$ch/.last_start 2>/dev/null || echo 0)
    [ $(( $(date +%s) - st )) -lt 21600 ] && continue       # started < 6 h ago -> a real run
    for pid in $(ls /proc | grep -E '^[0-9]+$'); do
      ls -l /proc/$pid/fd 2>/dev/null | grep -q -- "$lf" && { echo "$(date -u) $ch: stale lock held by $pid ($(tr '\0' ' ' < /proc/$pid/cmdline 2>/dev/null | cut -c1-120)) -> kill" >> /root/kanal/stale_lock.log; kill -9 $pid 2>/dev/null; }
    done
    rm -f "$lf"
  done
}
unstick_locks
start_pool() {  # $1 = max parallel, rest = channels of this pool
  local max=$1; shift; local running=0 ch order
  for ch in "$@"; do flock -n /tmp/kanal-$ch.lock -c true || running=$((running+1)); done
  order=$(for ch in "$@"; do echo "$(cat /root/kanal/$ch/.last_start 2>/dev/null || echo 0) $ch"; done | sort -n | awk '{print $2}' | tr '\n' ' ')
  # 2026-11-16 watchdog: ROOT CAUSE of funny/money/roblox silent since 15 Nov 17:50 UTC — $order was newline-separated,
  # so the TOP reorder below (case " $order " in *" $ch "*) never matched and dropped all 3 TOP channels from the pool.
  # tr '\n' ' ' keeps them; the guard re-adds any channel that still goes missing.
  # 2026-11-15 owner ("ko'proq ber"): the channels that get views start first when slots are short
  order="$(for ch in $TOP; do case " $order " in *" $ch "*) echo $ch;; esac; done) $(for ch in $order; do case " $TOP " in *" $ch "*) ;; *) echo $ch;; esac; done)"
  # 2026-11-17 watchdog: ufc, sleep, doodle and milo got NO run from 16 Nov 15:30 UTC (15+ h, Doodle/Milo/Wild Sketchbook
  # schedules emptied) — in game mode PARMK=3 and the 3 TOP channels took every slot every 20 min. Any channel whose
  # last start is > 2 h old now goes first (oldest first), so TOP-first can never starve the others again.
  now=$(date +%s)
  starved=$(for ch in $order; do st=$(cat /root/kanal/$ch/.last_start 2>/dev/null || echo 0); [ $((now-st)) -gt 7200 ] && echo "$st $ch"; done | sort -n | awk '{print $2}' | tr '\n' ' ')
  order="$starved $(for ch in $order; do case " $starved " in *" $ch "*) ;; *) echo $ch;; esac; done | tr '\n' ' ')"
  for ch in "$@"; do case " $(echo $order) " in *" $ch "*) ;; *) order="$order $ch";; esac; done
  for ch in $order; do
    [ $running -ge $max ] && break
    if flock -n /tmp/kanal-$ch.lock -c true; then
      date +%s > /root/kanal/$ch/.last_start
      # 2026-11-06: timeout — never let one hung worker hold its slot forever
      flock -n /tmp/kanal-$ch.lock timeout -k 60 5h python3 cloud/worker.py $ch >> /root/kanal/$ch/worker.log 2>&1 &
      running=$((running+1)); sleep 5
      # 2026-12-24 watchdog: a channel with nothing to do (paused hollow/bolt, idle) exits within seconds but still
      # used up one of the 2 Blender slots for this whole pass -> maxcat waited 4+ h with a free slot after WSL
      # restarted. If its lock is already free again, give the slot back.
      flock -n /tmp/kanal-$ch.lock -c true 2>/dev/null && running=$((running-1))
    fi
  done
}
mk=""; d3=""
for ch in $CHS; do case " $MAKERS " in *" $ch "*) mk="$mk $ch";; *) d3="$d3 $ch";; esac; done
# 2026-11-10 owner: CoD gameplay editor (1 long video + 3 Shorts per mission). Runs once per job file,
# resumes if interrupted (finished files are skipped). Output + progress: Videos\MW4\tayyor\holat.txt
if [ -f cloud/cod/job.json ]; then
  J=$(md5sum cloud/cod/job.json | cut -c1-12); mkdir -p /root/kanal/cod
  if [ ! -f /root/kanal/cod/done_$J ]; then
    ( flock -n 9 || exit 0
      nice -n 5 timeout 8h python3 cloud/cod/cod_edit.py cloud/cod/job.json >> /root/kanal/cod/edit.log 2>&1 && touch /root/kanal/cod/done_$J
    ) 9>/tmp/kanal-cod.lock &
  fi
fi
# 2026-11-13 owner: games he plays are recorded by Documents\avto_yozish\game_rec.py -> auto Shorts here (not uploaded
# until Claude approves them in cloud/cod/v4_ok.json)
if ls /mnt/c/Users/*/Documents/kanal_navbat/gameplay/*.json >/dev/null 2>&1; then
  ( flock -n 6 || exit 0; nice -n 6 timeout 6h python3 cloud/cod/auto_gameplay.py >> /root/kanal/cod/auto.log 2>&1 ) 6>/tmp/kanal-auto.lock &
fi
# 2026-11-13: Gemini watches YouTube links (cloud/cod/yt_savollar/*.json) -> E:\MW4_tayyor\gemini\yt_*.txt
( flock -n 7 || exit 0; timeout 2h python3 cloud/cod/yt_korish.py >> /root/kanal/cod/yt_korish.log 2>&1 ) 7>/tmp/kanal-yt.lock &
# 2026-11-11 owner: upload the edited MW4 videos to MW4 Campaign HD (own Cloud project), 1 long + 3 Shorts a day
if [ -s /root/kanal/cod/token.json ] && [ -f cloud/cod/cod_upload.py ]; then
  ( flock -n 8 || exit 0; timeout 14h python3 cloud/cod/cod_upload.py >> /root/kanal/cod/upload.log 2>&1 ) 8>/tmp/kanal-codup.lock &
fi
# 2026-11-11 owner: 2nd, Shorts-only channel MW4 Shorts Daily (its own B-set Shorts, each linking to the full mission)
if [ -s /root/kanal/cod2/token.json ] && [ -f cloud/cod/cod_upload.py ]; then
  ( flock -n 7 || exit 0; COD_CH=2 timeout 6h python3 cloud/cod/cod_upload.py >> /root/kanal/cod2/upload.log 2>&1 ) 7>/tmp/kanal-codup2.lock &
fi
start_pool $PARMK $mk
start_pool $PAR3D $d3
# 2026-12-25 watchdog: memory log once a minute on disk (survives a WSL restart) -> pc_git_heal.sh shows the last
# lines before each boot, so the report proves or rules out running out of memory.
( flock -n 4 || exit 0; end=$(( $(date +%s) + 1140 ))
  while [ $(date +%s) -lt $end ]; do
    echo "$(date -u +%FT%H:%M) $(free -m | awk '/^Mem:/{print "used "$3" avail "$7} /^Swap:/{print "swap "$3}' | tr '\n' ' ') blender=$(pgrep -c blender)" >> /root/kanal/mem.log
    sleep 60
  done; tail -3000 /root/kanal/mem.log > /root/kanal/mem.tmp && mv -f /root/kanal/mem.tmp /root/kanal/mem.log ) 4>/tmp/kanal-mem.lock &
# 2026-12-24 06 UTC watchdog: WSL restarted 5x in 4 h (boots exactly at task start times) and every restart killed the
# Dough Bros / Max Blender renders (Dough Bros: nothing published since 12-17). Most likely Windows goes to sleep
# while a render runs and the 20-min task wakes it with a fresh WSL. While any 3D render lock is held, ask Windows
# to stay awake (SetThreadExecutionState ES_CONTINUOUS|ES_SYSTEM_REQUIRED, the same request a video player makes;
# no power setting is changed, the request ends with the process). Max 6 h per pass, one keeper at a time.
# The encoded command = Add-Type SetThreadExecutionState from kernel32; call it with 0x80000001; Start-Sleep 300.
PSX=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
if [ -x "$PSX" ]; then
  ( flock -n 5 || exit 0; end=$(( $(date +%s) + 21600 ))
    while [ $(date +%s) -lt $end ]; do
      busy=""; for ch in $d3; do flock -n /tmp/kanal-$ch.lock -c true 2>/dev/null || busy=1; done
      [ -n "$busy" ] || break
      timeout 400 "$PSX" -NoProfile -NonInteractive -EncodedCommand QQBkAGQALQBUAHkAcABlACAALQBOAGEAbQBlACAAQQAgAC0ATgBhAG0AZQBzAHAAYQBjAGUAIABXACAALQBNAGUAbQBiAGUAcgBEAGUAZgBpAG4AaQB0AGkAbwBuACAAJwBbAEQAbABsAEkAbQBwAG8AcgB0ACgAIgBrAGUAcgBuAGUAbAAzADIALgBkAGwAbAAiACkAXQAgAHAAdQBiAGwAaQBjACAAcwB0AGEAdABpAGMAIABlAHgAdABlAHIAbgAgAHUAaQBuAHQAIABTAGUAdABUAGgAcgBlAGEAZABFAHgAZQBjAHUAdABpAG8AbgBTAHQAYQB0AGUAKAB1AGkAbgB0ACAAZgApADsAJwA7ACAAWwBXAC4AQQBdADoAOgBTAGUAdABUAGgAcgBlAGEAZABFAHgAZQBjAHUAdABpAG8AbgBTAHQAYQB0AGUAKAAyADEANAA3ADQAOAAzADYANAA5ACkAIAB8ACAATwB1AHQALQBOAHUAbABsADsAIABTAHQAYQByAHQALQBTAGwAZQBlAHAAIAAzADAAMAA= >/dev/null 2>&1 || sleep 60
    done ) 5>/tmp/kanal-awake.lock &
fi
wait

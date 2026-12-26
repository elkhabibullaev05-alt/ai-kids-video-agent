#!/usr/bin/env bash
# 2026-11-08: the PC worker stopped pushing status to GitHub on 7 Nov (~09:00 UTC) while still uploading.
# Called by run_all.sh every run: un-stick git (half-done rebase/merge, lock files), keep the HTTPS-read /
# SSH-443-write remotes, push what is waiting, and write a readable report to the owner's Documents folder
# (C:\Users\<user>\Documents\kanal_holat.txt) so Claude can read it through the desktop app. No secrets printed.
cd /opt/kanal/repo || exit 0
# 2026-11-09: a hard power-off left an EMPTY object file in .git ("object file ... is empty", "bad object HEAD"),
# so every channel failed to commit/pull/push and the fixes from GitHub could not arrive. Self-heal: when HEAD is
# unreadable, re-clone from GitHub, keep the broken copy as /opt/kanal/repo.bad_<time> (nothing deleted), and put
# this PC's results + untracked/ignored files back on top.
if ! git rev-parse -q --verify HEAD >/dev/null 2>&1 || git fsck --connectivity-only 2>&1 | grep -q "is empty"; then
  ts=$(date +%Y%m%d%H%M%S); cd /opt/kanal && rm -rf repo.new
  if GIT_TERMINAL_PROMPT=0 timeout 900 git clone -q --depth 50 https://github.com/elkhabibullaev05-alt/ai-kids-video-agent.git repo.new; then
    mv repo "repo.bad_$ts" && mv repo.new repo
    cp -a "repo.bad_$ts/cloud/results/." repo/cloud/results/ 2>/dev/null
    ( cd "repo.bad_$ts" && tar --exclude=./.git -cf - . ) | ( cd repo && tar --skip-old-files -xf - ) 2>/dev/null
    cd repo && git add -A cloud/results && \
      git -c user.name=kanal-worker -c user.email=worker@kanal.local commit -qm "[pc] results after repo re-clone $ts" 2>/dev/null
    echo "repo was corrupt -> re-cloned (old copy: /opt/kanal/repo.bad_$ts)"
  fi
  cd /opt/kanal/repo || exit 0
fi
R=elkhabibullaev05-alt/ai-kids-video-agent
DOC=$(ls -d /mnt/c/Users/*/Documents 2>/dev/null | grep -v -e Public -e Default | head -1)
OUT=${DOC:+$DOC/kanal_holat.txt}
{
echo "=== kanal holati $(date -u +%F' '%H:%M) UTC, host $(hostname) ==="
# 1. stuck states
for d in .git/rebase-merge .git/rebase-apply; do [ -d "$d" ] && { echo "stuck rebase -> abort"; git rebase --abort 2>&1 | tail -2; }; done
[ -f .git/MERGE_HEAD ] && { echo "stuck merge -> abort"; git merge --abort 2>&1 | tail -2; }
# 2026-12-16 watchdog: refs/heads/main.lock (depth 3) was left behind ~21:00 UTC 15 Dec -> every commit/pull failed
# ("cannot lock ref 'HEAD' ... main.lock: File exists") and all channels stopped; maxdepth 2 never reached it.
pgrep -x git >/dev/null 2>&1 || find .git -maxdepth 5 -name '*.lock' -mmin +15 -print -delete 2>/dev/null | sed 's/^/old lock removed: /'
# 2. remotes (read over HTTPS, write over SSH port 443; port 22 is blocked on this network)
git remote set-url origin https://github.com/$R.git
git remote set-url --push origin ssh://git@ssh.github.com:443/$R.git
git config core.sshCommand "ssh -i /root/.ssh/kanal_deploy -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=accept-new"
# 2026-11-09: the repo got an EMPTY object file twice in one day (WSL was killed mid-write while a game + renders ran).
# Make git flush every object/ref to disk before it counts as written, so a sudden stop cannot leave empty files.
git config core.fsync objects,derived-metadata,reference 2>/dev/null; git config core.fsyncMethod fsync 2>/dev/null
git config core.fsyncObjectFiles true 2>/dev/null
echo "branch: $(git status -sb | head -1)"
echo "local commits not on GitHub: $(git rev-list --count origin/main..HEAD 2>/dev/null)"
# 3. pull + push waiting commits
GIT_TERMINAL_PROMPT=0 timeout 120 git pull -q --rebase --autostash 2>&1 | tail -3 | sed 's/^/pull: /'
if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ] || [ "$(git rev-list --count HEAD..origin/main 2>/dev/null)" != "0" ]; then
  # pull could not rebase (conflict): take GitHub's tree, then put this PC's newer channel results back on top
  echo "pull conflict -> GitHub tree + this PC's results"
  git rebase --abort 2>/dev/null; rm -rf /tmp/kanal_res; cp -a cloud/results /tmp/kanal_res
  git fetch -q origin && git reset -q --hard origin/main && cp -a /tmp/kanal_res/. cloud/results/ && git add -A cloud/results && \
    git -c user.name=kanal-worker -c user.email=worker@kanal.local commit -qm "[pc] results after git repair" 2>/dev/null
fi
if GIT_TERMINAL_PROMPT=0 timeout 90 git push -q origin HEAD:main 2>/tmp/kp.err; then echo "PUSH: OK"
else echo "PUSH: XATO"; sed 's/^/  /' /tmp/kp.err | head -5
  echo "deploy key exists: $([ -s /root/.ssh/kanal_deploy ] && echo yes || echo NO)"
  echo "public key: $(cat /root/.ssh/kanal_deploy.pub 2>/dev/null)"
  timeout 25 ssh -i /root/.ssh/kanal_deploy -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=accept-new -p 443 -T git@ssh.github.com 2>&1 | head -2 | sed 's/^/  ssh test: /'
fi
echo "disk free: $(df -h / | awk 'NR==2{print $4}')"
# 2026-12-23 watchdog: since the laptop came back (12-23 06:50 UTC) WSL restarted every ~20 min (worker PIDs ~742
# with < 20 min uptime in every report) -> maxcat/doughbros Blender renders (hours) were killed mid-render and
# restarted 14 times, Dough Bros got nothing since 12-17. setup.ps1 registers KanalWorker with MultipleInstances
# Parallel + ExecutionTimeLimit 12 h; if the task now stops the running instance (StopExisting / short limit), WSL
# dies with it. Show the task settings and the WSL uptime here, and put the setup.ps1 values back when they differ.
echo "WSL uptime: $(awk '{printf "%d min", $1/60}' /proc/uptime)"
# 2026-12-24 watchdog: WSL still restarts every 1-4 h (19:49 UTC 12-23) and kills the Blender renders. Keep a boot log
# on disk (survives the restart) + memory, so the next report shows how often and whether memory ran out.
UP=$(awk '{print int($1)}' /proc/uptime); BOOT=$(date -u -d "-$UP sec" +%FT%H:%M 2>/dev/null)
mkdir -p /root/kanal; grep -q "^$BOOT" /root/kanal/boots.log 2>/dev/null || echo "$BOOT boot" >> /root/kanal/boots.log
echo "WSL boots (last 6, UTC): $(tail -6 /root/kanal/boots.log 2>/dev/null | awk '{print $1}' | tr '\n' ' ')"
echo "memory: $(free -m 2>/dev/null | awk '/^Mem:/{print "total "$2" MB, used "$3", free "$7" avail"} /^Swap:/{print "; swap used "$3"/"$2" MB"}' | tr -d '\n')"
tail -4 /root/kanal/mem.log 2>/dev/null | sed "s/^/  mem.log (last before now): /"  # 2026-12-25 watchdog
dmesg 2>/dev/null | grep -iE "out of memory|oom-kill|killed process" | tail -3 | sed 's/^/  oom: /'
# render progress of 3D jobs (frames already on disk survive a restart: the render resumes)
for wd in /root/kanal/*/work/*/frames; do
  [ -d "$wd" ] || continue; n=$(ls "$wd" 2>/dev/null | grep -c '^f_'); [ "$n" -gt 0 ] || continue
  tot=$(python3 -c "import json,sys;print(int(json.load(open(sys.argv[1]))['duration']*json.load(open(sys.argv[1])).get('fps',12)))" "${wd%/frames}/timeline.json" 2>/dev/null)
  echo "render progress: $(echo "$wd" | cut -d/ -f4,6) $n/${tot:-?} frames, last $(date -u -r "$(ls -t "$wd"/f_* | head -1)" +%H:%M 2>/dev/null)"
done
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
if [ -x "$PS" ]; then
  timeout 60 "$PS" -NoProfile -NonInteractive -Command '
    $t = Get-ScheduledTask -TaskName KanalWorker -ErrorAction SilentlyContinue
    if (-not $t) { "KanalWorker task: NOT FOUND"; exit }
    $s = $t.Settings; $lim = $s.ExecutionTimeLimit
    "KanalWorker task: state=$($t.State) instances=$($s.MultipleInstances) limit=$lim"
    $h = 99; if ($lim -and $lim -ne "PT0S") { try { $h = [System.Xml.XmlConvert]::ToTimeSpan($lim).TotalHours } catch {} }
    if ("$($s.MultipleInstances)" -ne "Parallel" -or $h -lt 6) {
      $s.MultipleInstances = "Parallel"; $s.ExecutionTimeLimit = "PT12H"
      try { Set-ScheduledTask -TaskName KanalWorker -Settings $s -ErrorAction Stop | Out-Null; "KanalWorker task: fixed -> Parallel, PT12H (setup.ps1 values)" }
      catch { "KanalWorker task: fix failed: $($_.Exception.Message)" }
    }
    # 2026-12-24 06 UTC watchdog: WSL boots land exactly on KanalWorker start times (:09/:29/:49) -> WSL was already
    # gone when the task fired, i.e. Windows slept/hibernated in between and the task woke it. Show the last
    # sleep/wake events (read only) so the next report proves or rules out sleep.
    try { $ev = Get-WinEvent -FilterHashtable @{LogName="System"; Id=42,107,506,507,1; StartTime=(Get-Date).AddHours(-6)} -MaxEvents 8 -ErrorAction Stop |
            Where-Object { $_.ProviderName -match "Kernel-Power|Power-Troubleshooter" }
          "sleep/wake events (6 h): " + (($ev | ForEach-Object { $_.TimeCreated.ToUniversalTime().ToString("HH:mm") + "=" + $(switch ($_.Id) { 42 {"sleep"} 107 {"resume"} 506 {"standby"} 507 {"standby-exit"} 1 {"wake"} }) }) -join " ")
    } catch { "sleep/wake events (6 h): none" }
    $p = (powercfg /getactivescheme) -join ""; "power plan: $p"
    # 2026-12-26 09 UTC watchdog: no sleep events, memory fine (750 MB used) and still WSL boots every ~40 min in pairs
    # (06:29/06:31, 07:09/07:11, 07:49/07:50) -> bolt/hollow renders (resumed today) never finish. Read only: show
    # .wslconfig (vmIdleTimeout / memory) and the last WSL/Hyper-V stop events so the next report names the cause.
    $wc = Join-Path $env:USERPROFILE ".wslconfig"; if (Test-Path $wc) { ".wslconfig: " + ((Get-Content $wc | Where-Object { $_ -match "\S" }) -join " | ") } else { ".wslconfig: none" }
    try { $wv = Get-WinEvent -FilterHashtable @{LogName="Application","System"; StartTime=(Get-Date).AddHours(-3)} -MaxEvents 400 -ErrorAction Stop |
            Where-Object { $_.ProviderName -match "Lxss|WSL|Hyper-V-Compute|Hyper-V-Worker|vmcompute" } | Select-Object -First 6
          foreach ($e in $wv) { "wsl event: " + $e.TimeCreated.ToUniversalTime().ToString("HH:mm") + " " + $e.ProviderName + " " + $e.Id + " " + (($e.Message -replace "\s+"," ").Substring(0, [Math]::Min(140, ($e.Message -replace "\s+"," ").Length))) }
          if (-not $wv) { "wsl events (3 h): none" }
    } catch { "wsl events (3 h): none" }
    # 2026-12-26 12 UTC watchdog: still WSL boots 11:29/11:31/12:09 with no sleep, no WSL event, memory 3 GB used;
    # hollow render died ~11:18, bolt ~12:07 (both EEVEE). Read only: did WINDOWS itself restart (crash/update) or
    # did the GPU driver reset (EEVEE uses the GPU through WSL /dev/dxg)? Show Windows boot time + those events.
    try { "windows boot: " + (Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime().ToString("MM-dd HH:mm") } catch {}
    try { $ce = Get-WinEvent -FilterHashtable @{LogName="System"; Id=41,6008,1001,4101,6005,6006,1074; StartTime=(Get-Date).AddHours(-6)} -MaxEvents 8 -ErrorAction Stop
          foreach ($e in $ce) { "win event: " + $e.TimeCreated.ToUniversalTime().ToString("HH:mm") + " " + $e.ProviderName + " " + $e.Id + " " + (($e.Message -replace "\s+"," ").Substring(0, [Math]::Min(110, ($e.Message -replace "\s+"," ").Length))) }
    } catch { "win events (6 h): none" }' 2>&1 | tr -d '\r' | head -26
fi
# GPU path used by Blender EEVEE inside WSL (d3d12 = real GPU via /dev/dxg, llvmpipe = CPU)
if [ -e /dev/dxg ]; then echo "gpu: /dev/dxg present"; else echo "gpu: no /dev/dxg"; fi
if command -v glxinfo >/dev/null 2>&1; then echo "gl: $(timeout 20 glxinfo -B 2>/dev/null | grep -iE 'renderer string' | head -1)"; fi
for ch in maxcat doughbros hollow bolt roblox funny money ufc sleep doodle milo; do
  echo "--- $ch: $(python3 -c "import json;d=json.load(open('cloud/results/$ch/status.json'));print(d.get('time'),d.get('stage'),d.get('error','')[:150])" 2>/dev/null)"
  tail -4 /root/kanal/$ch/worker.log 2>/dev/null | cut -c1-220 | sed 's/^/    /'
  [ -f /root/kanal/$ch/maker.log ] && tail -6 /root/kanal/$ch/maker.log | cut -c1-220 | sed 's/^/    maker: /'
done
echo "--- stale locks (run_all.sh unstick_locks):"; tail -5 /root/kanal/stale_lock.log 2>/dev/null | sed "s/^/    /"
# 2026-11-16 watchdog: funny/money/roblox silent since 15 Nov 17:50 UTC and Documents is not always connected to the
# cloud watchdog -> also show running workers + held locks, and push this report to GitHub (cloud/results/pc_holat.txt).
echo "--- running workers (pid, seconds, cmd):"; ps -eo pid,etimes,args 2>/dev/null | grep -E "worker\.py|makers/|yt-dlp|ffmpeg|blender" | grep -v grep | cut -c1-160 | head -20 | sed 's/^/    /'
echo "--- held channel locks:"; for lf in /tmp/kanal-*.lock; do [ -e "$lf" ] && { flock -n "$lf" -c true 2>/dev/null && echo "    $lf free" || echo "    $lf HELD"; }; done
} > /tmp/kanal_holat.txt 2>&1
[ -n "$OUT" ] && cp -f /tmp/kanal_holat.txt "$OUT"
if [ "$(cat /root/kanal/.holat_push 2>/dev/null)" != "$(date -u +%F%H)" ]; then  # at most once an hour
  cp -f /tmp/kanal_holat.txt cloud/results/pc_holat.txt && git add cloud/results/pc_holat.txt && \
    git -c user.name=kanal-worker -c user.email=worker@kanal.local commit -qm "[pc] holat" 2>/dev/null && \
    GIT_TERMINAL_PROMPT=0 timeout 90 git push -q origin HEAD:main 2>/dev/null && date -u +%F%H > /root/kanal/.holat_push
fi
exit 0

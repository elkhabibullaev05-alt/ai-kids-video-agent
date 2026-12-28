@echo off
chcp 65001 >nul
rem Kanal ishchisi (WSL Ubuntu-24.04 + KanalWorker) to'xtab qolganda: bir marta ikki marta bosing.
set L=%USERPROFILE%\Documents\kanal_qayta_log.txt
echo ==== %date% %time% > "%L%"
echo  Kanal ishchisi qayta yoqilmoqda, oynani yopmang...
wsl.exe --shutdown >> "%L%" 2>&1
wsl.exe -l -v >> "%L%" 2>&1
wsl.exe -l -q 2>nul | findstr /r /i /c:"U.b.u.n.t.u.-.2.4" >nul
if errorlevel 1 (
  echo  Ubuntu topilmadi - qayta o'rnatilmoqda. Chiqqan savollarga "Ha/Yes" bosing.
  echo distro yo'q, setup.ps1 >> "%L%"
  powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://raw.githubusercontent.com/elkhabibullaev05-alt/ai-kids-video-agent/main/cloud/windows/setup.ps1 | iex"
) else (
  echo distro bor, KanalWorker ishga tushirildi >> "%L%"
  wsl.exe -d Ubuntu-24.04 -u root -- bash -c "df -h / | tail -1; cd /opt/kanal/repo && git log -1 --format=%%ci" >> "%L%" 2>&1
  schtasks /run /tn KanalWorker >> "%L%" 2>&1
  echo  Tayyor. 20 daqiqada ishchi o'zi ishlaydi.
)
pause

@echo off
chcp 65001 > nul
setlocal
cd /d "%~dp0"
set "CONTROL_CENTER_PROFILE=%~dp0control_center_profile.json"
if defined ALEFRONTIER_PROFILE (
  set "CONTROL_CENTER_PROFILE=%ALEFRONTIER_PROFILE%"
)
if exist "%CONTROL_CENTER_PROFILE%" (
  for /f "usebackq delims=" %%L in (`powershell -NoProfile -Command "$cfg = Get-Content '%CONTROL_CENTER_PROFILE%' -Raw | ConvertFrom-Json; if($cfg.ALEFRONTIER_DATA_ROOT){ Write-Output \"set ALEFRONTIER_DATA_ROOT=$($cfg.ALEFRONTIER_DATA_ROOT)\" }; if($cfg.ALEFRONTIER_PC_QUEUE){ Write-Output \"set ALEFRONTIER_PC_QUEUE=$($cfg.ALEFRONTIER_PC_QUEUE)\" }; if($cfg.ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE){ Write-Output \"set ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE=$($cfg.ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE)\" }; if($cfg.ALEFRONTIER_GMAIL_POLL_MINUTES){ Write-Output \"set ALEFRONTIER_GMAIL_POLL_MINUTES=$($cfg.ALEFRONTIER_GMAIL_POLL_MINUTES)\" }"`)
  do call %%L
)
if exist "dist\AleFrontier-ControlCenter\AleFrontier-ControlCenter.exe" (
  start "" "dist\AleFrontier-ControlCenter\AleFrontier-ControlCenter.exe"
  exit /b 0
)
pythonw control_center_gui.py
if errorlevel 1 python control_center_gui.py
endlocal

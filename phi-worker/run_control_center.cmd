@echo off
chcp 65001 > nul
setlocal
cd /d "%~dp0"
set "CONTROL_CENTER_PROFILE=%~dp0control_center_profile.json"
if defined ALEFRONTIER_PROFILE (
  set "CONTROL_CENTER_PROFILE=%ALEFRONTIER_PROFILE%"
)
if exist "%CONTROL_CENTER_PROFILE%" (
  for /f "usebackq delims=" %%L in (`powershell -NoProfile -File "%~dp0load_control_center_profile.ps1" -ProfilePath "%CONTROL_CENTER_PROFILE%"`) do call %%L
)
if exist "dist\AleFrontier-ControlCenter\AleFrontier-ControlCenter.exe" (
  start "" "dist\AleFrontier-ControlCenter\AleFrontier-ControlCenter.exe"
  exit /b 0
)
pythonw control_center_gui.py
if errorlevel 1 python control_center_gui.py
endlocal

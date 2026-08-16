@echo off
setlocal
cd /d "%~dp0"
python -m PyInstaller --noconfirm --clean --windowed --specpath build --name AleFrontier-ControlCenter control_center_gui.py
if errorlevel 1 exit /b 1
echo dist\AleFrontier-ControlCenter\AleFrontier-ControlCenter.exe
endlocal

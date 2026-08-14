@echo off
setlocal
cd /d "%~dp0"
python.exe pc_auto_worker.py %*
endlocal

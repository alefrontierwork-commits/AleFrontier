@echo off
setlocal
cd /d "%~dp0"
py -3 pc_auto_worker.py %*
endlocal

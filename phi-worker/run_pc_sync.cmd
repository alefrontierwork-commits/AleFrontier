@echo off
setlocal
cd /d "%~dp0"
python pc_sync.py %*
endlocal

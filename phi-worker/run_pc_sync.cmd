@echo off
setlocal
cd /d "%~dp0"
"C:\Users\ahnse\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" pc_sync.py %*
endlocal

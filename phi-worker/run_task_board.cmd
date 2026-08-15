@echo off
setlocal
cd /d "%~dp0"
start "" /b "C:\Users\ahnse\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\pythonw.exe" task_board.py
endlocal

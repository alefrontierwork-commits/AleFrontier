@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: run_gmail_poll.cmd gmail-export.json
  exit /b 2
)
python gmail_poll.py "%~1"
endlocal

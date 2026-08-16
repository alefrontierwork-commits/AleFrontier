@echo off
setlocal
cd /d "%~dp0"
python gmail_api_poll.py
endlocal

@echo off
setlocal
if "%ROUTER_API_TOKEN%"=="" echo Warning: ROUTER_API_TOKEN is not set.
if "%CODEX_REVIEW_URL%"=="" echo Info: Codex review is fail-closed until CODEX_REVIEW_URL is set.
if "%CLAUDE_REVIEW_URL%"=="" echo Info: Claude review is fail-closed until CLAUDE_REVIEW_URL is set.
"C:\Users\ahnse\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" "%~dp0integrated_agent.py"
endlocal

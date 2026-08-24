@echo off
setlocal EnableExtensions
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0..\scripts\verify.ps1"
exit /b %ERRORLEVEL%

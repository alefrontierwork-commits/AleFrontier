@echo off
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"
set "PYTHON=%~dp0.venv\Scripts\python.exe"
if not exist "%PYTHON%" (
  echo Virtual environment not found. Run setup_pc_environment.ps1 first.
  exit /b 1
)
set "ALEFRONTIER_PC_QUEUE=%~dp0tmp-test-queue"
set "TEMP=%~dp0tmp-test-temp"
set "TMP=%~dp0tmp-test-temp"
set "TEST_FILES="
for %%F in (test_*.py) do set "TEST_FILES=!TEST_FILES! %%F"
"%PYTHON%" -m pytest -q !TEST_FILES! -p no:cacheprovider --basetemp "%~dp0tmp-test-pytest"

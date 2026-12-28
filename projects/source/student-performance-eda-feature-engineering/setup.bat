@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python project_runner.py setup
) else (
  py -3 project_runner.py setup
)
pause

@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 -m app.main
) else (
    python -m app.main
)
if errorlevel 1 (
    echo.
    echo AI Workstation could not start. Confirm Python 3 is installed with Tk support.
    pause
)
endlocal

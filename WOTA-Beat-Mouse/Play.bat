@echo off
setlocal
cd /d "%~dp0"
set "RUNNER="
for %%P in ("%~dp0.venv\Scripts\python.exe" "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" "python.exe") do (
    if not defined RUNNER (
        "%%~P" -X utf8 -c "import av,numpy,pygame,sounddevice,tkinter; assert pygame.IS_CE" >nul 2>&1
        if not errorlevel 1 set "RUNNER=%%~P"
    )
)
if defined RUNNER goto ready
py -3.12 -c "import sys" >nul 2>&1
if errorlevel 1 (
    python -m venv .venv
) else (
    py -3.12 -m venv .venv
)
if errorlevel 1 goto failure
set "RUNNER=%~dp0.venv\Scripts\python.exe"
"%RUNNER%" -m pip install -r requirements.txt
if errorlevel 1 goto failure
:ready
"%RUNNER%" -X utf8 main.py %*
if errorlevel 1 goto failure
exit /b 0
:failure
echo WOTA BEAT could not start. Check Python 3.12 and requirements.txt.
pause
exit /b 1

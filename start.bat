@echo off
title KoraGuard 3D Launcher (AWS Strands Agents)
echo ====================================================
echo   KORAGUARD 3D - Global Winter Fog Radar Launcher
echo   Powered by AWS Strands Agents SDK + MapLibre 3D
echo ====================================================
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python 3.10+ not found. Install from https://www.python.org/downloads/
    pause
    exit /b 1
)

if exist ".env" (
    for /f "usebackq tokens=1,* delims==" %%A in (".env") do set "%%A=%%B"
)

if "%GEMINI_API_KEY%"=="" (
    set /p GEMINI_API_KEY="Paste your free Google AI Studio GEMINI_API_KEY: "
    echo GEMINI_API_KEY=%GEMINI_API_KEY%> .env
)

echo [1/3] Checking Python dependencies...
pip install -q -r backend\requirements.txt

echo [2/3] Starting AWS Strands Backend on http://127.0.0.1:8000 ...
start "KoraGuard Backend (AWS Strands)" cmd /k "cd /d %~dp0backend && set GEMINI_API_KEY=%GEMINI_API_KEY% && uvicorn main:app --reload --port 8000"

echo [3/3] Starting 3D Globe Frontend on http://127.0.0.1:3000 ...
start "KoraGuard Frontend (3D Globe)" cmd /k "cd /d %~dp0frontend && python -m http.server 3000"

timeout /t 4 /nobreak >nul
start http://127.0.0.1:3000
echo.
echo KoraGuard 3D is LIVE! Close the two server windows whenever you want to stop.
pause
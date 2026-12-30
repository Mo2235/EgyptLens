@echo off
cd /d "%~dp0"
if not exist index.pt (echo index.pt is missing. Copy it from Drive into this folder. & pause & exit /b)
python -m pip install -r requirements.txt
if errorlevel 1 (echo Install failed. & pause & exit /b)
if not exist cloudflared.exe curl -L -o cloudflared.exe https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe
start "EgyptLens API" cmd /k python -m uvicorn main:app --port 8000
echo Look below for the https://....trycloudflare.com link
cloudflared.exe tunnel --url http://127.0.0.1:8000
pause

@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Node.js is not installed. & pause & exit /b 1)
start "" http://127.0.0.1:8765/
node tools\preview-server.mjs

@echo off
cd /d "%~dp0"
where node >nul 2>&1 || (echo Install Node.js 22 or newer from nodejs.org & pause & exit /b 1)
if not exist .env copy .env.example .env >nul
node --env-file-if-exists=.env server.js
pause

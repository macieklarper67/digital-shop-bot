@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist .env (
    echo The .env file was not found. Copy .env.example to .env and fill in the tokens!
    copy .env.example .env
    pause
    exit /b 1
)
python bot.py
pause

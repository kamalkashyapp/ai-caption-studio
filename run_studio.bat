@echo off
title AI Viral Caption Studio
echo ===================================================
echo     ⚡ Starting AI Viral Caption Studio ⚡
echo ===================================================
echo.

cd /d "%~dp0"

echo [1/2] Opening Caption Studio in your web browser...
start "" "%~dp0index.html"

echo [2/2] Starting local Faster-Whisper AI Server...
echo (Word-by-word automatic voice transcription ready)
echo.

python transcribe_api.py

pause

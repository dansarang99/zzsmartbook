@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ====================================================================
echo   ZZ SmartNotebook Audio ^& Stitch MP4 Studio ($0 Unlimited)
echo   http://127.0.0.1:8791/
echo ====================================================================
python server.py --port 8791 --open
pause

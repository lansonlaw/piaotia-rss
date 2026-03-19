@echo off
chcp 65001 >nul
echo ========================================
echo Piaotia RSS Server
echo ========================================
echo.
echo Server URL: http://localhost:8000
echo RSS Feed: http://localhost:8000/piaotia_rss.xml
echo.
echo Note: Closing this window will stop the server
echo.
python -m http.server 8000 --directory "%~dp0"
pause
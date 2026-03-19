@echo off
chcp 65001 >nul
echo ========================================
echo Piaotia RSS Update Tool
echo ========================================
echo.

python "%~dp0piaotia_rss_generator.py"

echo.
echo ========================================
echo Press any key to exit...
pause >nul
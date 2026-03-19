@echo off
chcp 65001 >nul
echo ========================================
echo Piaotia RSS - Auto Update and Push
echo ========================================
echo.

cd /d "%~dp0"

echo [1/3] Generating RSS files...
python piaotia_rss_generator.py
if %errorlevel% neq 0 (
    echo ERROR: RSS generation failed
    pause
    exit /b 1
)

echo.
echo [2/3] Committing to Git...
git add *.xml
if %errorlevel% neq 0 (
    echo WARNING: No git repository detected
    echo Please run: git init
    echo Then add remote: git remote add origin https://github.com/lansonlaw/piaotia-rss.git
    pause
    exit /b 1
)

for /f "tokens=2 delims==" %%a in ('wmic OS Get localdatetime /value') do set "dt=%%a"
set "timestamp=%dt:~0,4%-%dt:~4,2%-%dt:~6,2% %dt:~8,2%:%dt:~10,2%:%dt:~12,2%"

git commit -m "Auto update RSS - %timestamp%"
if %errorlevel% neq 0 (
    echo WARNING: No changes to commit
    pause
    exit /b 0
)

echo.
echo [3/3] Pushing to GitHub...
git push
if %errorlevel% neq 0 (
    echo ERROR: Push failed
    echo Please check:
    echo 1. GitHub credentials configured
    echo 2. Permission to push to repository
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! RSS updated and pushed to GitHub
echo ========================================
echo.
echo RSS Link:
echo https://lansonlaw.github.io/piaotia-rss/piaotia_rss.xml
echo.
pause
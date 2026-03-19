@echo off
chcp 65001 >nul
echo ========================================
echo GitHub Repository Setup Assistant
echo ========================================
echo.

cd /d "%~dp0"

echo [Step 1] Local repository is ready
echo.

echo [Step 2] Please create GitHub repository in browser:
echo.
echo 1. Visit: https://github.com/new
echo 2. Repository name: piaotia-rss
echo 3. Select: Public
echo 4. DO NOT check "Initialize this repository with a README"
echo 5. Click: Create repository
echo.
pause

echo.
echo [Step 3] Adding remote repository and pushing...
echo.

git remote add origin https://github.com/lansonlaw/piaotia-rss.git
if %errorlevel% neq 0 (
    echo Remote repository already exists, skipping...
)

git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Push failed!
    echo.
    echo Possible reasons:
    echo 1. Repository name incorrect (should be piaotia-rss)
    echo 2. Repository not created yet
    echo 3. GitHub credentials not configured
    echo.
    echo Solutions:
    echo 1. Check: https://github.com/lansonlaw/piaotia-rss exists
    echo 2. If not exists, create it first
    echo 3. If exists, may need to configure Personal Access Token
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Pushed to GitHub!
echo ========================================
echo.
echo Your RSS Link:
echo https://lansonlaw.github.io/piaotia-rss/piaotia_rss.xml
echo.
echo Next steps:
echo 1. Visit: https://github.com/lansonlaw/piaotia-rss/settings/pages
echo 2. Source: Deploy from a branch
echo 3. Branch: main / (root)
echo 4. Click Save
echo.
echo Wait 1-2 minutes, your RSS will be accessible!
echo.
pause
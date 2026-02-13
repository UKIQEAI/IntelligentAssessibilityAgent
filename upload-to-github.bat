@echo off
echo 🚀 Uploading Intelligent Accessibility Assistant to GitHub...

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git is not installed. Please install Git first.
    pause
    exit /b 1
)

REM Initialize git repository
echo 📦 Initializing Git repository...
git init

REM Add all files
echo 📁 Adding files...
git add .

REM Create initial commit
echo 💾 Creating initial commit...
git commit -m "Initial commit: Intelligent Accessibility Assistant"

REM Prompt for GitHub repository URL
echo.
echo 🔗 Please create a new repository on GitHub first, then enter the URL:
echo Example: https://github.com/yourusername/intelligent-accessibility-assistant.git
set /p REPO_URL="Repository URL: "

REM Add remote origin
echo 🌐 Adding remote origin...
git remote add origin %REPO_URL%

REM Push to GitHub
echo ⬆️ Pushing to GitHub...
git branch -M main
git push -u origin main

echo.
echo ✅ Successfully uploaded to GitHub!
echo 📖 Next steps:
echo    1. Check DEPLOYMENT.md for AWS Lightsail deployment
echo    2. Set up GitHub Actions secrets for automated deployment
echo    3. Test your deployment locally with: docker-compose up
echo.
pause
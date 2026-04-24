@echo off
chcp 65001 >nul
echo ========================================
echo     Bilibili Video Downloader
echo ========================================
echo.

if "%~1"=="" (
    echo Usage: download.bat ^<BV_ID^> [quality]
    echo Example: download.bat BV1xx411x7hD
    echo          download.bat BV1xx411x7hD 720p
    echo.
    echo Supported qualities: 360p, 480p, 720p, 1080p ^(default^)
    echo.
    echo How to get BV ID:
    echo   1. Open a Bilibili video page
    echo   2. Copy the BV ID from the URL
    echo   3. Example: https://www.bilibili.com/video/BV1xx411x7hD
    echo               The BV ID is: BV1xx411x7hD
    pause
    exit /b 1
)

set BVID=%~1
set QUALITY=%~2
if "%~2"=="" set QUALITY=1080p

echo 📋 BV ID: %BVID%
echo 🎯 Quality: %QUALITY%
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not detected
    echo Please install Python: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python is installed
echo.
echo 🚀 Starting download...
echo.

if "%~2"=="" (
    python bilibili_downloader.py %BVID%
) else (
    python bilibili_downloader.py %BVID% %QUALITY%
)

if errorlevel 1 (
    echo.
    echo 💔 Download failed
    pause
    exit /b 1
) else (
    echo.
    echo ✅ Download completed!
    echo 📁 Files saved in 'downloads' folder
    pause
)

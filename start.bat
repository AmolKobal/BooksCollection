@echo off
REM ============================================================================
REM   Book Collection Manager - Startup Script
REM   Windows Batch File (.bat)
REM ============================================================================

setlocal enabledelayedexpansion

REM Define colors and styling
cls
echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║                                                                            ║
echo ║        📚 BOOK COLLECTION MANAGER - Starting Application...              ║
echo ║                                                                            ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
set PROJECT_DIR=%SCRIPT_DIR%

echo [*] Project Directory: %PROJECT_DIR%

REM Check if Python is installed
echo [*] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ Found: %PYTHON_VERSION%

REM Check if requirements.txt exists
echo.
echo [*] Checking project files...
if not exist "%PROJECT_DIR%requirements.txt" (
    echo ❌ ERROR: requirements.txt not found
    echo Expected location: %PROJECT_DIR%requirements.txt
    pause
    exit /b 1
)
echo ✅ Found requirements.txt

if not exist "%PROJECT_DIR%app.py" (
    echo ❌ ERROR: app.py not found
    echo Expected location: %PROJECT_DIR%app.py
    pause
    exit /b 1
)
echo ✅ Found app.py

REM Check if venv exists, if not create it
echo.
echo [*] Checking virtual environment...
if not exist "%PROJECT_DIR%venv" (
    echo [!] Virtual environment not found, creating one...
    python -m venv "%PROJECT_DIR%venv"
    if errorlevel 1 (
        echo ❌ ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment found
)

REM Activate virtual environment
echo.
echo [*] Activating virtual environment...
call "%PROJECT_DIR%venv\Scripts\activate.bat"
if errorlevel 1 (
    echo ⚠️  Warning: Could not activate virtual environment
    echo Continuing without virtual environment...
)

REM Install/upgrade dependencies
echo.
echo [*] Installing/upgrading dependencies...
echo This may take a minute on first run...
python -m pip install -r "%PROJECT_DIR%requirements.txt" --quiet
if errorlevel 1 (
    echo ❌ ERROR: Failed to install dependencies
    echo Try running: pip install -r requirements.txt
    pause
    exit /b 1
)
echo ✅ Dependencies installed

REM Check if Flask is properly installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Flask installation verification failed
    pause
    exit /b 1
)
echo ✅ Flask verified

REM Display startup information
echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║                                                                            ║
echo ║                    ✅ Ready to Start Application!                         ║
echo ║                                                                            ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.
echo 📍 Server will start at: http://localhost:5000
echo.
echo 🌐 The app will open in your browser automatically
echo    If not, visit: http://localhost:5000
echo.
echo ⏹️  To stop the server: Press Ctrl+C
echo.
echo 📚 For documentation, see:
echo    - QUICKSTART.md (5-minute guide)
echo    - README.md (complete guide)
echo    - ARCHITECTURE.md (design details)
echo.
timeout /t 3 /nobreak

REM Change to project directory
cd /d "%PROJECT_DIR%"

REM Start Flask app
echo.
echo ╔════════════════════════════════════════════════════════════════════════════╗
echo ║  Starting Flask Server...                                                  ║
echo ╚════════════════════════════════════════════════════════════════════════════╝
echo.

REM Try to open browser (optional)
if exist "%ProgramFiles%\Google\Chrome\Application\chrome.exe" (
    timeout /t 2 /nobreak
    start "" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" "http://localhost:5000"
) else if exist "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe" (
    timeout /t 2 /nobreak
    start "" "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe" "http://localhost:5000"
) else if exist "%ProgramFiles%\Mozilla Firefox\firefox.exe" (
    timeout /t 2 /nobreak
    start "" "%ProgramFiles%\Mozilla Firefox\firefox.exe" "http://localhost:5000"
) else (
    echo 💡 Tip: Open your browser and navigate to http://localhost:5000
)

REM Start the Flask application
python "%PROJECT_DIR%app.py"

REM If app exits, show a message
echo.
echo ⏹️  Flask server stopped
echo.
pause

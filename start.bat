@echo off
title MediCare Hospital - Starting...
color 0B

echo.
echo  ============================================
echo    MediCare Hospital Appointment System
echo  ============================================
echo.

:: ── Step 1: Check Python is installed ──
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo  [ERROR] Python is not installed or not in PATH.
    echo  Please install Python from https://python.org
    echo.
    pause
    exit /b 1
)

:: ── Step 2: Move into the project folder ──
cd /d "%~dp0"

:: ── Step 3: Activate virtual environment if it exists ──
if exist "venv\Scripts\activate.bat" (
    echo  [OK] Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo  [INFO] No venv found - using system Python.
    echo  [TIP]  Run: python -m venv venv   to create one.
    echo.
)

:: ── Step 4: Install / verify dependencies quietly ──
echo  [OK] Checking dependencies...
pip install -r requirements.txt --quiet --disable-pip-version-check
if errorlevel 1 (
    color 0C
    echo  [ERROR] Failed to install dependencies.
    echo  Make sure requirements.txt exists and pip works.
    echo.
    pause
    exit /b 1
)

:: ── Step 5: Open browser after short delay ──
echo  [OK] Opening browser in 3 seconds...
start "" /b cmd /c "timeout /t 3 /nobreak >nul && start http://127.0.0.1:5000"

:: ── Step 6: Start Flask ──
echo.
echo  ============================================
echo   Server running at: http://127.0.0.1:5000
echo   Admin panel      : http://127.0.0.1:5000/admin/login
echo   Admin login      : admin / admin123
echo.
echo   Press CTRL+C to stop the server.
echo  ============================================
echo.

set FLASK_APP=app.py
set FLASK_ENV=development
python app.py

:: ── If Flask exits, pause so user can read any errors ──
echo.
echo  [INFO] Server stopped.
pause

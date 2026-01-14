@echo off
REM Quick Start Script for IQFT Project
REM This script sets up and runs the IQFT implementation

echo ================================================================
echo   IQFT Project - Quick Start
echo ================================================================
echo.

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Virtual environment found.
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo No virtual environment found. It appears one already exists in this directory.
    echo Continuing without creating a new one...
)

echo.
echo Installing/Updating dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo Error: Failed to install dependencies.
    echo Please check your internet connection and try again.
    pause
    exit /b 1
)

echo.
echo ================================================================
echo   Running Installation Verification
echo ================================================================
echo.

python verify_installation.py

if %errorlevel% neq 0 (
    echo.
    echo Verification failed. Please fix the issues above and try again.
    pause
    exit /b 1
)

echo.
echo ================================================================
echo   Running Main IQFT Program
echo ================================================================
echo.

python main.py

echo.
echo ================================================================
echo   Execution Complete
echo ================================================================
echo.

pause

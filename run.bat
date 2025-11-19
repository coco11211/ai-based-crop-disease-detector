@echo off
echo ========================================
echo Starting Crop Disease Detector...
echo ========================================
echo.

python main.py

if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo Application exited with an error
    echo ========================================
    pause
)

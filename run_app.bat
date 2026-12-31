@echo off
title Farm Animal Feed Calculator
cd /d "%~dp0"
color 0A

echo ==========================================
echo      FARM ANIMAL FEED CALCULATOR
echo          Developed by Abdul Hadi
echo ==========================================
echo.
echo Starting Application...
echo.

py main.py

if errorlevel 1 (
    echo.
    echo Application failed to start.
    echo Check Python installation and project files.
    pause
)

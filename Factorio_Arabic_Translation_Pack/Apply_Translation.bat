@echo off
title Factorio Arabic Translation Installer
echo ============================================================
echo      Factorio Arabic Translation Installer / Uninstaller
echo ============================================================
echo.
python inject_translations.py
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python was not found on your system!
    echo Please install Python 3 from the Microsoft Store or https://www.python.org
    echo then try running this tool again.
    echo.
)
pause

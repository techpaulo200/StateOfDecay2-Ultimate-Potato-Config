@echo off
setlocal EnableExtensions EnableDelayedExpansion

set "CONFIG_DIR=%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor"
set "BACKUP_ROOT=%LOCALAPPDATA%\StateOfDecay2\Saved\Config\UltimatePotatoBackup"

echo =====================================================================
echo   State of Decay 2 - Ultimate Potato Config v1.2.0 (Restore Backup)
echo =====================================================================
echo.
echo IMPORTANT: Close State of Decay 2 before continuing!
echo.

if not exist "%BACKUP_ROOT%" (
    echo [ERROR] No backups found in:
    echo   %BACKUP_ROOT%
    pause
    exit /b 1
)

set "LATEST="
for /f "delims=" %%D in ('dir /b /ad /o-n "%BACKUP_ROOT%"') do (
    if not defined LATEST set "LATEST=%%D"
)

if not defined LATEST (
    echo [ERROR] No backup folders found in:
    echo   %BACKUP_ROOT%
    pause
    exit /b 1
)

set "BACKUP_DIR=%BACKUP_ROOT%\%LATEST%"
echo Latest backup found: %LATEST%
echo Path: %BACKUP_DIR%
echo.
set /p "CONFIRM=Restore this backup now? (Y/N): "
if /I not "%CONFIRM%"=="Y" (
    echo Cancelled. Nothing was changed.
    exit /b 0
)

for %%F in (Engine.ini GameUserSettings.ini Scalability.ini) do (
    if exist "%CONFIG_DIR%\%%F" (
        attrib -r "%CONFIG_DIR%\%%F" >nul 2>&1
    )
    if exist "%BACKUP_DIR%\%%F" (
        copy /Y "%BACKUP_DIR%\%%F" "%CONFIG_DIR%\%%F" >nul
        if errorlevel 1 (
            echo [ERROR] Failed to restore %%F.
            pause
            exit /b 1
        )
    )
)

echo.
echo [OK] Restored backup from %LATEST%.
echo.
pause
exit /b 0

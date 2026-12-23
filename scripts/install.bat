@echo off
setlocal EnableExtensions EnableDelayedExpansion

set "CONFIG_DIR=%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor"
set "BACKUP_ROOT=%LOCALAPPDATA%\StateOfDecay2\Saved\Config\UltimatePotatoBackup"
set "REPO_ROOT=%~dp0.."

echo =====================================================================
echo   State of Decay 2 - Ultimate Potato Config v1.2.0 (Installer)
echo =====================================================================
echo.
echo IMPORTANT: Close State of Decay 2 before continuing!
echo.

if not exist "%CONFIG_DIR%" (
    echo [ERROR] Config folder not found:
    echo   %CONFIG_DIR%
    echo.
    echo Launch and close State of Decay 2 once to generate the config files.
    echo.
    pause
    exit /b 1
)

echo Choose a preset:
echo   [1] ultra-potato  (640x480 @ 60%% | 40 FPS cap | Extreme)
echo   [2] playable-low  (854x480 16:9 @ 75%% | 40 FPS cap | Balanced)
echo   [3] Cancel
echo.
set /p "CHOICE=Enter 1, 2 or 3: "

if "%CHOICE%"=="1" (
    set "PRESET=ultra-potato"
) else if "%CHOICE%"=="2" (
    set "PRESET=playable-low"
) else (
    echo Cancelled. Nothing was changed.
    exit /b 0
)

set "PRESET_DIR=%REPO_ROOT%\presets\%PRESET%"
if not exist "%PRESET_DIR%\Engine.ini" (
    echo [ERROR] Preset folder is missing or incomplete:
    echo   %PRESET_DIR%
    pause
    exit /b 1
)

for /f %%T in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss"') do set "STAMP=%%T"
if not defined STAMP set "STAMP=manual"
set "BACKUP_DIR=%BACKUP_ROOT%\%STAMP%"

echo.
echo [1/3] Creating backup in:
echo   %BACKUP_DIR%
mkdir "%BACKUP_DIR%" >nul 2>&1

for %%F in (Engine.ini GameUserSettings.ini Scalability.ini) do (
    if exist "%CONFIG_DIR%\%%F" (
        attrib -r "%CONFIG_DIR%\%%F" >nul 2>&1
        copy /Y "%CONFIG_DIR%\%%F" "%BACKUP_DIR%\%%F" >nul
        if errorlevel 1 (
            echo [ERROR] Failed to back up %%F. Aborting.
            pause
            exit /b 1
        )
    )
)

echo [2/3] Installing preset "%PRESET%"...
for %%F in (Engine.ini GameUserSettings.ini Scalability.ini) do (
    attrib -r "%CONFIG_DIR%\%%F" >nul 2>&1
    copy /Y "%PRESET_DIR%\%%F" "%CONFIG_DIR%\%%F" >nul
    if errorlevel 1 (
        echo [ERROR] Failed to copy %%F.
        pause
        exit /b 1
    )
)

echo [3/3] Optional: protect Engine.ini and Scalability.ini?
echo       (Prevents the game from wiping custom tweaks on launch.)
echo       GameUserSettings.ini stays writable so volume/gamma still save.
echo.
set /p "RO=Set Engine.ini and Scalability.ini as Read-Only? (Y/N): "
if /I "%RO%"=="Y" (
    attrib +r "%CONFIG_DIR%\Engine.ini" >nul 2>&1
    attrib +r "%CONFIG_DIR%\Scalability.ini" >nul 2>&1
    echo   Read-Only enabled for Engine.ini and Scalability.ini.
) else (
    echo   Read-Only not enabled.
)

echo.
echo [OK] Done! Backup saved at:
echo   %BACKUP_DIR%
echo To revert later, run scripts\restore.bat
echo.
pause
exit /b 0

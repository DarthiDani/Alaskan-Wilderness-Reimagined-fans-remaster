@echo off
setlocal
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\modpack-zip-sync.ps1" -Mode Install
set "RESULT=%ERRORLEVEL%"
echo.
pause
exit /b %RESULT%

@echo off
REM Handling: Unclassified - public
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\start-galaxy.ps1" %*
if errorlevel 1 pause

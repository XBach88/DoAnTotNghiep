@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0xem_co_so_du_lieu.ps1"
if errorlevel 1 pause

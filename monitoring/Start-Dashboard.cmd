@echo off
cd /d "%~dp0.."
python monitoring/dashboard.py --open
if errorlevel 1 pause

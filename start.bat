@echo off
title Harley's - Staff Attendance
echo ======================================================================
echo   Harley's - Staff Attendance
echo   Opening at: http://localhost:8198
echo ======================================================================
cd /d "%~dp0backend"
python face_tracker.py
pause

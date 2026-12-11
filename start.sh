#!/usr/bin/env bash
echo "Starting Harley's - Staff Attendance on http://localhost:8198..."
cd "$(dirname "$0")/backend"
python3 face_tracker.py

#!/usr/bin/env python3
"""
JINI Telemetry Daemon — Auto-refreshes live empire data every 60 seconds.
Runs in background, keeps jini.html always current with real numbers.
"""
import time
import subprocess
import sys
from pathlib import Path

TELEMETRY_SCRIPT = Path("./sapphire-brain/jini_telemetry_engine.py")
INTERVAL = 60  # seconds

print(f"[JINI DAEMON] Starting. Refreshing every {INTERVAL}s.", flush=True)
while True:
    try:
        result = subprocess.run(
            [sys.executable, str(TELEMETRY_SCRIPT)],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            print(f"[JINI DAEMON] ✅ Telemetry refreshed.", flush=True)
        else:
            print(f"[JINI DAEMON] ⚠️ Error: {result.stderr[:200]}", flush=True)
    except Exception as e:
        print(f"[JINI DAEMON] ⚠️ Exception: {e}", flush=True)
    time.sleep(INTERVAL)

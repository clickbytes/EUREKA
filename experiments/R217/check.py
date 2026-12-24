"""Replay exact analytical R217 controls with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for filename in ("tidal.py", "inverse.py", "direct.py", "clock.py", "clock_review.py"):
    subprocess.run([sys.executable, ROOT / filename], check=True)
print("PASS R217 F01–F05 and independent reconstruction")

#!/usr/bin/env python3
"""Run the three independent R102 controls used by P054."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
for name in ("band_check.py", "smooth_check.py", "independent_check.py"):
    path = ROOT / "experiments" / "R102" / name
    result = subprocess.run([sys.executable, str(path)], cwd=ROOT, check=False)
    if result.returncode:
        raise SystemExit(result.returncode)
print("PASS R102/P054")

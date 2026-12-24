"""Replay R219 exact operator, amplitude-phase and common-metric checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for filename in ("operator_check.py", "wkb.py", "common.py", "review_independent.py"):
    subprocess.run([sys.executable, ROOT / filename], check=True)
print("PASS R219 F01–F05")

"""Replay R218 exact action, response and feasibility checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for filename in ("action.py", "reversal.py", "inverse.py", "review.py", "review_independent.py"):
    subprocess.run([sys.executable, ROOT / filename], check=True)
print("PASS R218 F01–F05")

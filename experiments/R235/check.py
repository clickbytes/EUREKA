"""Replay R235 exact checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for n in range(1, 6):
    subprocess.run([sys.executable, "-u", ROOT / f"F0{n}.py"], check=True)
subprocess.run([sys.executable, "-u", ROOT / "review_independent.py"], check=True)
print("PASS R235 F01–F05 and review checks")

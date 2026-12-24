"""Replay the exact R271 checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, "-B", ROOT / f"F0{i}.py"], check=True)
subprocess.run([sys.executable, "-B", ROOT / "review_independent.py"], check=True)
print("PASS R271 F01-F05 and review")

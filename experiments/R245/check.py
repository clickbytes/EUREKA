"""Replay R245 exact checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for n in range(1, 6):
    subprocess.run([sys.executable, "-u", str(ROOT / f"F0{n}.py")], check=True, cwd=ROOT)
subprocess.run([sys.executable, "-u", str(ROOT / "review_independent.py")], check=True, cwd=ROOT)
print("PASS R245 F01-F05 and review")

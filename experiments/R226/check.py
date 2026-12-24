"""Replay the exact R226 controls with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.stdout.reconfigure(line_buffering=True)
for i in range(1, 6):
    subprocess.run([sys.executable, ROOT / f"F0{i}.py"], check=True)
if (ROOT / "review_independent.py").exists():
    subprocess.run([sys.executable, ROOT / "review_independent.py"], check=True)
print("PASS R226 F01-F05")

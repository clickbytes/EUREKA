"""Replay the exact R239 checks with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.stdout.reconfigure(line_buffering=True)
for name in ["F01.py", "F02.py", "F03.py", "F04.py", "F05.py", "review_independent.py"]:
    subprocess.run([sys.executable, ROOT / name], check=True)
print("PASS R239 F01-F05 and review")

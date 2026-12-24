"""Replay the exact R266 checks."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for name in [f"F0{i}.py" for i in range(1, 6)] + ["review_independent.py"]:
    subprocess.run([sys.executable, "-B", ROOT / name], check=True)
print("PASS R266 F01-F05 and review")

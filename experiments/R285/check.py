"""Run all exact checks of R285."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for k in range(1, 6):
    subprocess.run([sys.executable, str(HERE / f"F0{k}.py")], check=True)
subprocess.run([sys.executable, str(HERE / "review_independent.py")], check=True)
print("R285 PASS: F01-F05 exact checks")

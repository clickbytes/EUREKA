"""R290: run all exact checks."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / f"F0{i}.py")], check=True)
subprocess.run([sys.executable, str(here / "review_independent.py")], check=True)
print("PASS R290")

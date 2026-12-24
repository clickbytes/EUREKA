"""R259 exact checks. Run from any directory."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
for n in range(1, 6):
    subprocess.run([sys.executable, "-B", str(here / f"F0{n}.py")], check=True, cwd=here)
subprocess.run([sys.executable, "-B", str(here / "review_independent.py")], check=True, cwd=here)
print("PASS R259")

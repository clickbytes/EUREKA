"""Run all R231 checks, the author's and the reviewer's."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for name in [f"F0{i}.py" for i in range(1, 6)] + ["review_independent.py"]:
    subprocess.run([sys.executable, str(HERE / name)], check=True)
print("PASS R231")

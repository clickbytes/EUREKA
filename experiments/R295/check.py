"""R295: run all target checks."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for name in ["F01.py", "F02.py", "F03.py", "F04.py", "F05.py", "review_independent.py"]:
    subprocess.run([sys.executable, str(HERE / name)], check=True, stdout=subprocess.DEVNULL, timeout=60)
print("PASS R295")

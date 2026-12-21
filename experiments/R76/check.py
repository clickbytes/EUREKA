"""Run independent cold sphere checks."""
import subprocess
import sys
from pathlib import Path
for name in ("fermion_check.py","threshold_check.py","radius_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

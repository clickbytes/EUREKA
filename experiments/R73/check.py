"""Run independent lattice comparison checks."""
import subprocess
import sys
from pathlib import Path
for name in ("inverse_check.py", "continuum_check.py", "calibration_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

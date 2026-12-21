"""Run R67 independent controls."""
import subprocess
import sys
from pathlib import Path
for name in ("motion_check.py", "energy_check.py", "pressure_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

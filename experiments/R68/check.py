"""Run independent work and sensor controls."""
import subprocess
import sys
from pathlib import Path
for name in ("energy_check.py", "pressure_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

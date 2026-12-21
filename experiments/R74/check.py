"""Run independent TOV solver and calibrated finite-sensor bounds."""
import subprocess
import sys
from pathlib import Path
for name in ("autonomous_check.py","enclosure_check.py","sensor_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

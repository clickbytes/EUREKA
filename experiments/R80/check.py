"""Run independent checks."""
import subprocess
import sys
from pathlib import Path
for name in ["phase_check.py","histories_check.py","cooling_check.py"]:
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

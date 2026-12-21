"""Run independent checks."""
import subprocess
import sys
from pathlib import Path
for name in ["normalization_check.py","charges_check.py","identifiability_check.py"]:
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

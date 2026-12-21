"""Run independent carrier and transfer network checks."""
import subprocess
import sys
from pathlib import Path
for name in ("model_check.py", "reciprocity_check.py", "network_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

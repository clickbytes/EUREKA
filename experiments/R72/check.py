"""Run independent analytic, regular TOV and scaling checks."""
import subprocess
import sys
from pathlib import Path
for name in ("analytic_check.py", "numerical_check.py", "scaling_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

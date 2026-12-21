"""Run independent Objectivity two-origin comparison checks."""
import subprocess
import sys
from pathlib import Path
for name in ("scale_check.py","composition_check.py","contrast_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

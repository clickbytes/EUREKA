"""Run independent Objectivity action and optical checks."""
import subprocess
import sys
from pathlib import Path
for name in ("action_check.py","optical_check.py","consistency_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

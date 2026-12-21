"""Run independent Objectivity correspondence checks."""
import subprocess
import sys
from pathlib import Path
for name in ("matter_check.py", "thermo_check.py", "trace_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

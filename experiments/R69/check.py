"""Run independent direct cross-project transformation controls."""
import subprocess
import sys
from pathlib import Path
for name in ("trace_check.py", "coupling_check.py", "clock_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

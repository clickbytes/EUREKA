"""Run frozen R84 checks."""
from pathlib import Path
import subprocess
import sys
for script in sorted(Path(__file__).parent.glob('*_check.py')):
    subprocess.run([sys.executable, script], check=True)

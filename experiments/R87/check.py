"""Run frozen R87 exact and numerical controls."""
from pathlib import Path
import subprocess,sys
for script in sorted(Path(__file__).parent.glob('*_check.py')):
    subprocess.run([sys.executable,script],check=True)

"""Run exact finite pairwise energy controls."""
import subprocess
import sys
from pathlib import Path
for name in ("spectrum_check.py","readings_check.py","probes_check.py"):
    subprocess.run([sys.executable, Path(__file__).with_name(name)], check=True)

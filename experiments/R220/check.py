"""Replay the exact R220 controls with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for name in ('F01.py', 'F02.py', 'F03.py', 'F04.py', 'F05.py', 'review_independent.py'):
    subprocess.run([sys.executable, ROOT / name], check=True)
print('PASS R220 F01-F05 and independent review controls')

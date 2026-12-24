"""Replay the exact R232 controls and the independent review with the same interpreter."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for name in ('F01.py', 'F02.py', 'F03.py', 'F04.py', 'F05.py', 'review_independent.py'):
    done = subprocess.run([sys.executable, ROOT / name], capture_output=True, text=True)
    if done.returncode:
        sys.exit(f'FAIL {name}\n{done.stdout}{done.stderr}')
print('PASS R232 F01-F05 and independent review controls')

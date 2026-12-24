#!/usr/bin/env python
"""Run all R275 checks."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
for n in range(1, 6):
    subprocess.run([sys.executable, str(here / f'F0{n}.py')], check=True, stdout=subprocess.DEVNULL)
    print(f'PASS R275/F0{n}')
subprocess.run([sys.executable, str(here / 'review_independent.py')], check=True, stdout=subprocess.DEVNULL)
print('PASS R275 independent review checks')
print('PASS R275 F01-F05 and review checks')

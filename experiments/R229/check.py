"""Replay all R229 checks. Each script runs in its own process, concurrently."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
names = ['F01', 'F02', 'F03', 'F04', 'F05']
if (here / 'review_independent.py').exists():
    names.append('review_independent')
jobs = [(n, subprocess.Popen([sys.executable, str(here / (n + '.py'))], cwd=here,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for n in names]
failed = []
for n, job in jobs:
    out, _ = job.communicate(timeout=60)
    print(out, end='')
    if job.returncode:
        failed.append(n)
if failed:
    raise SystemExit('FAIL R229: ' + ', '.join(failed))
print('PASS R229')

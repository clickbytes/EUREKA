import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / ('F%02d.py' % i))], check=True, cwd=here)
subprocess.run([sys.executable, str(here / 'review_independent.py')], check=True, cwd=here,
               capture_output=True)
print('PASS R268')

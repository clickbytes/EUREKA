import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / ('F%02d.py' % i))], check=True, cwd=here)
if (here / 'review_independent.py').is_file():
    subprocess.run([sys.executable, str(here / 'review_independent.py')], check=True, cwd=here)
print('PASS R293')

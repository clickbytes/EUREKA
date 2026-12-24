import pathlib, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
for i in range(1, 6):
    subprocess.run([sys.executable, str(here / f'F0{i}.py')], check=True)
if (here / 'review_independent.py').exists():
    subprocess.run([sys.executable, str(here / 'review_independent.py')], check=True)
print('R288 PASS')

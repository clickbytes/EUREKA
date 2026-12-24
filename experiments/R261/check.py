"""R261 replay: runs every author check."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
for name in ('F01', 'F02', 'F03', 'F04', 'F05', 'review_independent'):
    subprocess.run([sys.executable, str(here / (name + '.py'))], check=True)
print('PASS R261 F01-F05 and review check')

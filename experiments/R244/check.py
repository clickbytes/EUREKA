"""R244 replay: runs every target check."""
import pathlib, subprocess, sys
here = pathlib.Path(__file__).resolve().parent
for name in ('F01', 'F02', 'F03', 'F04', 'F05', 'review_independent'):
    subprocess.run([sys.executable, str(here / (name + '.py'))], check=True)
print('PASS R244')

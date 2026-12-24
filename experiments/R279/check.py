"""Run all R279 checks."""
import pathlib
import runpy
import sys

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
for name in ('F01', 'F02', 'F03', 'F04', 'F05', 'review_independent'):
    runpy.run_path(str(here / f'{name}.py'), run_name='__main__')
print('R279 PASS')

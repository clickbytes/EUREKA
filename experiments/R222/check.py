"""Run all R222 exact checks and the review checks; save the output."""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
names = [f'F0{i}.py' for i in range(1, 6)] + ['review_independent.py']
lines = []
for name in names:
    run = subprocess.run([sys.executable, str(here / name)], capture_output=True,
                         text=True, timeout=55)
    lines.append(run.stdout + run.stderr)
    if run.returncode:
        sys.exit(''.join(lines) + f'FAIL R222: {name}')
lines.append('PASS R222: F01-F05 exact checks and independent review checks\n')
(here / 'verification.txt').write_text(''.join(lines))
print(''.join(lines), end='')

import subprocess, sys, pathlib

here = pathlib.Path(__file__).resolve().parent
names = [f'F0{i}.py' for i in range(1, 6)] + ['review_independent.py']
for name in names:
    p = subprocess.run([sys.executable, str(here/name)], capture_output=True, text=True, timeout=55)
    if p.returncode:
        print(p.stdout, p.stderr)
        sys.exit(f'{name} failed')
    print(p.stdout.strip())
print('PASS R227: F01-F05 and reviewer exact checks')

"""Run frozen exact and numerical controls."""
from pathlib import Path
import json
import subprocess,sys
for script in sorted(Path(__file__).parent.glob('*_check.py')):
    subprocess.run([sys.executable,script],check=True)

root=Path(__file__).resolve().parents[2]
paperdir=root/'papers'/'P047'
registry=json.loads((paperdir/'registry.json').read_text())
equations=registry['equations']
assert [row['id'] for row in equations]==[f'F{i:02d}' for i in range(1,6)]
known={row['id'] for row in equations}
seen=set()
assumptions=set(registry['assumptions'])
for row in equations:
    for parent in row['parents']:
        if parent.startswith('A'):
            assert parent in assumptions, (row['id'],parent)
        elif parent.startswith('F'):
            assert parent in seen and parent in known, (row['id'],parent)
        elif '/' in parent and parent.startswith('P'):
            paper_id,eqid=parent.split('/')
            upstream=json.loads((root/'papers'/paper_id/'registry.json').read_text())
            assert eqid in {item['id'] for item in upstream['equations']}, (row['id'],parent)
        else:
            raise AssertionError((row['id'],parent))
    seen.add(row['id'])
assert (paperdir/'paper.tex').is_file()
assert (paperdir/'final-equations.tex').is_file()
assert (paperdir/'paper.pdf').is_file()
for filename in ('final-equations.png','final-equations.svg'):
    assert (paperdir/filename).is_file()
source=(paperdir/'final-equations.tex').read_text()
assert all(f'F{i:02d}' in source for i in range(1,6))
print('PASS P047 registry parent order and required rendered artifacts')

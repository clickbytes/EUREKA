"""Descriptive Git counts only. No inference of worker or review durations."""
from collections import Counter
import json
from pathlib import Path
import subprocess


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


base, end = 'a5e826b', '1f878a0'
commits = git('log','--reverse','--format=%h %ct',base+'..'+end).splitlines()
times = {line.split()[0]:int(line.split()[1]) for line in commits}
print('commits',len(commits),'first to last seconds',max(times.values())-min(times.values()))
print('last new package to final log seconds',times[end]-times['73fd987'])
totals, counts, statuses = Counter(), Counter(), Counter()
for f in git('diff','--name-only',base,end).splitlines():
    p = Path(f)
    if f.startswith('papers/P057/'):
        group = 'previous paper correction'
    elif f.startswith('papers/'):
        group = 'renders' if p.suffix in {'.pdf','.svg','.png'} else 'paper sources and registries'
    elif f.startswith('experiments/'):
        group = 'experiment code' if p.suffix=='.py' else 'experiment records'
    else:
        group = 'coordination and tools'
    counts[group]+=1
    totals[group]+=int(git('cat-file','-s',end+':'+f))
for key in sorted(totals):
    print(key,counts[key],totals[key])
print('all changed files and final bytes',sum(counts.values()),sum(totals.values()))
for n in range(64,75):
    rows = json.loads(git('show',f'{end}:papers/P{n:03}/registry.json'))['equations']
    statuses.update(row['status'] for row in rows)
print('new rows by status',dict(statuses))
print('new rows per 45-minute budget',sum(statuses.values()))

# Advisory contexts on the B03 input tree, independent of the historical Git counts.
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tools'))
import batch
import passports
nodes=batch.catalog()
keys=passports.ranked(passports.priorities(nodes,json.loads(Path('docs/pins.json').read_text())))[:5]
for group in [[k] for k in keys]+[keys]:
    closure=batch.closure(nodes,group)
    print(' '.join(group), 'nodes',len(closure),'formulas',sum('expression' in n for n in closure.values()),
          'check labels',len({n['check'] for n in closure.values() if 'check' in n}),
          'papers',len({k[:4] for k in closure}))

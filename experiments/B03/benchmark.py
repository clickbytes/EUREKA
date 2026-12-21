"""B03 engineering comparison. Run from repository root with the configured Python."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from statistics import median
import json
import hashlib
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))


def run(*args):
    return subprocess.check_output([sys.executable, *args], cwd=ROOT, timeout=180)


def baseline():
    start = time.perf_counter()
    p = subprocess.Popen([sys.executable, '-u', 'tools/check.py', '--pins'], cwd=ROOT,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        print(f'{time.perf_counter()-start:.6f}\t{line}', end='', flush=True)
    if p.wait():
        raise SystemExit(p.returncode)


def paired(name, separate, combined):
    trials = []
    for i in range(3):
        calls = [separate, combined]
        times, outputs = [None]*2, [None]*2
        for j in ([0,1] if i%2 == 0 else [1,0]):
            start = time.perf_counter()
            outputs[j] = calls[j]()
            times[j] = time.perf_counter()-start
        if outputs[0] != outputs[1]:
            raise ValueError(f"{name} trial {i+1} output mismatch")
        trials.append(times)
    a, b = map(median, zip(*trials))
    print(name, json.dumps(dict(trials=trials, medians=[a,b], ratio=a/b)), flush=True)


def profile():
    import batch
    import formula_controls as controls
    import normal_forms as nf
    from passports import priorities, ranked
    nodes = batch.catalog()
    forms = {k:v for k,v in nodes.items() if 'expression' in v}
    mapped = [k for k,v in forms.items() if nf.form(k,v) is not None]
    board = ranked(priorities(nodes, json.loads((ROOT/'docs/pins.json').read_text())))
    print('formula_count',len(forms),'papers',len({k.split('/')[0] for k in forms}),
          'mapped',mapped,'batch_root',controls.ROOT_ID,flush=True)
    for key in board[:5]:
        parents = batch.closure(nodes,[key])
        print(key, 'formulas_in_closure',sum('expression' in n for n in parents.values()),
              'mapped_in_closure',sorted(set(mapped) & set(parents)),flush=True)
    print('current_top_five_direct_mappings',sorted(set(board[:5]) & set(mapped)))
    print('R111-R121 records',sum(int(k[1:4]) in range(64,75) for k in forms))
    print('all_cross_paper_formula_edges',sum(k[:4]!=parent[:4] and parent in forms
          for k,v in forms.items() for parent in v['parents']))
    keys = list(nf.SNAPSHOTS)
    if set(keys)!=set(mapped) or controls.ROOT_ID not in mapped:
        raise ValueError('Translation drift')
    # Control operations only. The production queue also checks its pinned registry hash.
    if hashlib.sha256((ROOT/'papers/P001/registry.json').read_bytes()).hexdigest()!=batch.PILOT_SHA:
        raise ValueError('Pilot drift')
    program = ("import sys,json;from tools.formula_controls import solve;"
               "print(json.dumps([solve(op) for op in sys.argv[1:]]))")
    operations = list(batch.OPERATIONS)
    def controls_for(*ops):
        return json.loads(run('-c',program,*ops))
    paired('five_controls',lambda:[controls_for(op)[0] for op in operations],
           lambda:controls_for(*operations))
    def compare_pairs():
        items = [json.loads(run('tools/research.py','compare',a,b,'--normalize'))
                 for a,b in combinations(keys,2)]
        return [{k:item[k] for k in ('ids','premises','algebra')} for item in items]
    paired('six_comparisons',compare_pairs,lambda:json.loads(run('tools/research.py','scan')))
    scripts = [f'experiments/R{i}/check.py' for i in range(111,122)]
    def concurrent():
        with ThreadPoolExecutor(max_workers=3) as pool:
            return list(pool.map(run,scripts))
    paired('eleven_checks',lambda:list(map(run,scripts)),concurrent)


if __name__ == '__main__':
    if sys.argv[1:] == ['--baseline']:
        baseline()
    elif not sys.argv[1:]:
        profile()
    else:
        raise SystemExit('Expected no options or --baseline')

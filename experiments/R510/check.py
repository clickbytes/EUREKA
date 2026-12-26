"""Invert R509's interpolant. No network calls."""
import hashlib
import json
from math import hypot, log, sqrt
from pathlib import Path


def load(n, digest):
    raw = (Path(__file__).resolve().parents[1] / f'R{n}/results.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest
    return json.loads(raw)


def interval(a, b, mu, sigma, k):
    low, high = mu - k*sigma, mu + k*sigma
    assert min(a, b, low, sigma) > 0
    if a == b:
        return (0., .96) if low <= a <= high else (1., 0.)
    return sorted(.96 * (log(y/a) / log(b/a)) for y in (low, high))


def joint(i, j):
    lo, hi = max(0., i[0], j[0]), min(.96, i[1], j[1])
    return (lo, hi) if lo <= hi else None


def ellipse(u, v):
    q = -2 * log(.05)
    disc = (q-u*u)*(q-v*v)
    if disc < 0:
        return None
    roots = [(u*v + sign*sqrt(disc))/q for sign in (-1, 1)]
    return roots if roots[0] < 1 and roots[1] > -1 else None


assert interval(2, 2, 3, 1, 1) == (0, .96)
assert not joint(interval(1, 1, 3, 1, 1), (0, .96))
assert abs(interval(4, 2, 3, 1, 1)[1] - .96) < 1e-14 and interval(4, 2, 3, 1, 1)[0] == 0
assert not joint((0, .3), (.4, .9))
assert joint((0, .3), (.3, .9)) == (.3, .3)
assert ellipse(0, 0) == [-1, 1] and ellipse(3, 0) is None
base = load(507, 'db050362a9516fd3eca0c8b05af44ccbb54cc990e53ca47ae7cb834ddd87eb15')
new = load(509, 'b0e58b4bab41fda1b50b148a08ed4ffb4db322dfe5673a925553486d3a4086c8')
rows = new['analysis']['quadratic']
std = base['standard']
for sample, center, err in [('PDG2025', .245, .003), ('LBT2026', .2458, .0013)]:
    tested = set()
    counts = [0]*4
    for row in rows:
        if (row['helium'], row['shift_pct'], row['baryon']) != (sample, 1, 'fixed'):
            continue
        last, = [r for r in rows if r['baryon'] == 's1 f0.96' and all(
            row[k] == r[k] for k in ('helium','shift_pct','c','C','rates','counting','he'))]
        rate = row['rates']
        obs = [(center, hypot(err, std['primat']['sig']['Yp'])),
               (2.513, hypot(.028, std[rate]['sig']['DH']))]
        for tag in row['inputs']:
            key = "{c}:{C}:0.01|{counting}{he}|".format(**row) + tag + '|' + rate
            assert key not in tested
            tested.add(key)
            a, b = base['runs'][key], new['runs']['wb0.96:'+key]
            for data, ref in [(a, row), (b, last)]:
                u, v = [(x-m)/s for x, (m,s) in zip(data, obs)]
                assert max(abs(x-y) for x,y in zip((u,v), ref['inputs'][tag])) < .00051
            windows = [joint(*(interval(x,y,m,s,k) for x,y,(m,s) in zip(a,b,obs)))
                       for k in (1.91,1.96,2.01)]
            inside = u*u+v*v <= -2*log(.05)
            for i, ok in enumerate([*windows, inside]):
                counts[i] += bool(ok)
            assert bool(windows[1] and windows[1][1] == .96) == (max(abs(u),abs(v)) <= 1.96)
            if windows[-1] or inside:
                print(sample, key, windows, 'endpoint', u, v, u*u+v*v, ellipse(u,v))
    print(sample, len(tested), counts)
    assert len(tested) == 128
    assert counts == ([2, 2, 4, 2] if sample == "PDG2025" else [0]*4)
print('PASS R510')

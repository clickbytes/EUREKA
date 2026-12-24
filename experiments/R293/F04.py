import json
import pathlib
import sympy as sp

data = json.loads((pathlib.Path(__file__).resolve().parent / 'ledger-snapshot.json').read_text())
P, L = data['premises'], data['laws']


def base(case, trail=()):
    assert case not in trail
    out = set()
    for key, (verdict, _) in L[case]['verdicts'].items():
        if verdict == 'REDUNDANT':
            continue
        src = P[key].get('from')
        out |= base(src, (*trail, case)) if src else {key}
    return out


total = set().union(*(base(c) for c in L))
assert len(L) == 62 and len(total) == 324
for key in ('CWT', 'EJO', 'COM', 'SPC', 'PHN', 'COS', 'LGT', 'RAY', 'EGN', 'DIM', 'QNT', 'OSP', 'NOO', 'FRF'):
    assert key in P
assert 'FRE' not in P and 'EIK' not in P
assert len(total | {'CWT', 'EJO', 'SPC', 'PHN', 'COS'}) == 324
assert 'SPA' not in P and 'TSL' not in P and {'EGN', 'EJO'} <= total
assert len(total | {'FRE', 'EIK'}) == 326
assert len(total | {'FRE', 'EIK', 'SPA', 'TSL'}) == 328

# surface brightness two ways: Liouville and area/luminosity distance
z = sp.symbols('z', positive=True)
dA = sp.symbols('dA', positive=True)
DL = (1 + z)**2 * dA
assert sp.simplify((dA / DL)**2 - (1 + z)**-4) == 0
print('PASS F04')

"""Exact comparison of all reviewed cards. Reads translation/D*.json. No fit, no simulation."""
import json, pathlib, sys
import sympy as s
ROOT = pathlib.Path(__file__).resolve().parents[2]
R = s.Rational
fp = s.Symbol('fp')
rows = []
for p in sorted((ROOT/'translation').glob('D*.json')):
    for c in json.loads(p.read_text())['cards']:
        if '2' not in c.get('reviewed', {}): continue
        for r in c['responses']:
            if s.sympify(r['dim']) == 0:
                a, b, m = (s.sympify(r[k]) for k in ('v', 'L', 'M'))
                assert s.simplify(a+b+m) == 0
                rows.append((c['id'], r['of'], a, b, m))
# F01: v and M are independent directions once the sum rule holds, so two numbers carry everything
blind = [r for r in rows if all(s.simplify(x) == 0 for x in r[2:])]
only = [r for r in rows if s.simplify(r[4]) == 0 and r not in blind]
grav = [r for r in rows if s.simplify(r[4]) != 0]
names = sorted(set().union(*(x.free_symbols for r in rows for x in r[2:])) - {fp}, key=str)
sample = {fp: R(48, 1000), **{q: R(1, 3+2*i) for i, q in enumerate(names)}}
M = s.Matrix([[x.subs(sample) for x in r[2:]] for r in rows])
assert M.rank() == 2             # the sum rule allows no more; the cards reach it
# F03: orbit relation. period in ticks T, radius in rods r, and m_e/m_p
T, rr, mu = s.Matrix([1-5*fp, -5+5*fp, 4]), s.Matrix([1-3*fp, -3+3*fp, 2]), s.Matrix([1-fp, fp-1, 0])
assert s.expand(T-2*rr+mu) == s.zeros(3, 1)
assert s.expand(T-2*rr-mu) != s.zeros(3, 1)  # negative control
# F03: one moving value v, thresholds of R298
one = lambda a, b, m=0: s.expand(a+R(2, 9)*b)
assert one(1, 0)-one(0, 1) == R(7, 9)
val = lambda x: x.subs(fp, R(48, 1000))
clock = one(1-fp, fp-1)          # hyperfine/optical, nuclear factor left out
orbit = one(T[0], T[1])
assert s.simplify(clock-R(7, 9)*(1-fp)) == 0
ratio = val(orbit)/val(clock)
# F02: low-energy alpha when the electroweak couplings are fixed far above v, one loop
quarks = lambda *q: 3*sum(R(*x)**2 for x in q)
S = 3+quarks((2, 3), (1, 3), (2, 3))+R(2, 9)*quarks((2, 3), (1, 3), (1, 3))
coef = (R(4, 3)*S-7)/(2*s.pi)
assert s.simplify(coef-R(43, 1)/(54*s.pi)) == 0
full = R(4, 3)*(3+quarks((2, 3), (1, 3), (2, 3), (1, 3), (2, 3), (1, 3)))-7
assert full == R(11, 3)          # known sum of the standard-model coefficients (5/3)(41/10) - 19/6
assert R(5, 3)*R(41, 10)-R(19, 6) == R(11, 3)
# F02: families, i.e. rows whose full vectors are proportional and contain no unknown but fp
fam = {'A': s.Matrix([1-fp, fp-1, 0]), 'B': s.Matrix([2*fp, 2-2*fp, -2]), 'C': s.Matrix([1+fp, 1-fp, -2])}
members = {k: [] for k in fam}
for r in rows:
    v = s.Matrix(r[2:])
    if r in blind or not v.free_symbols <= {fp}: continue
    for k, f in fam.items():
        if s.simplify(v.cross(f)) == s.zeros(3, 1): members[k].append(r[0])
assert s.simplify(fam['B']+fam['A']-fam['C']) == s.zeros(3, 1)
fields = {k: sorted({c[:2] for c in v}) for k, v in members.items()}
assert {k: len(v) for k, v in members.items()} == {'A': 26, 'B': 9, 'C': 10} and len(rows) == 115 and len(blind) == 36
get = lambda card, start: next(s.Matrix(r[2:]) for r in rows if r[0] == card and r[1].startswith(start))
assert s.expand(get('D2-04', 'period in clock ticks at fixed J')-T) == s.zeros(3, 1)
assert s.expand(get('D2-04', 'radius in Bohr radii at fixed J')-rr) == s.zeros(3, 1)
assert s.Matrix.hstack(get('D6-01', 'm_e/m_p'), get('D6-01', 'm_p/M')).rank() == 2
z, tE, H = get('D2-02', 'z'), get('D7-04', 't_E'), get('D8-01', 'H/m_e, nucleon dust')
assert all(s.expand(x-fam['C']) == s.zeros(3, 1) for x in (z, -tE, 2*H))
assert get('D7-03', 'entropy')+2*s.Matrix([-fp, fp-1, 1]) == s.zeros(3, 1)
out = dict(families={k: len(v) for k, v in members.items()}, fields=fields, rows=len(rows), blind=len(blind), only_v_over_L=len(only), with_M=len(grav),
           clock=float(val(clock)), orbit=float(val(orbit)), orbit_over_clock=float(ratio), alpha=float(coef/137))
if __name__ == '__main__':
    if '-v' in sys.argv:
        print(json.dumps(out))
        for r in rows: print(r[0], '|', r[1], '|', 'blind' if r in blind else 'M' if r in grav else 'v/L', '|', s.factor(one(r[2], r[3])))
    print('PASS R307')

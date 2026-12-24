#!/usr/bin/env python
"""R275/F05: relations to FR12, FR13, FR14."""
from sympy import symbols, sqrt, diff, simplify, solve, expand

x, y, px, py, w = symbols('x y px py omega', real=True)

def acc(H):
    out = []
    for c in (x, y):
        v = [diff(H, px), diff(H, py)][(x, y).index(c)]
        dv = (diff(v, x) * diff(H, px) + diff(v, y) * diff(H, py)
              - diff(v, px) * diff(H, x) - diff(v, py) * diff(H, y))
        out.append(expand(dv))
    return out

H1 = (px**2 + py**2) / 2 + w**2 * (x**2 + y**2) / 2
H2 = px * py + w**2 * x * y
assert acc(H1) == acc(H2) == [-w**2 * x, -w**2 * y]
assert expand(H1 - H2) != 0  # one classical law, two generators

# FR14 relativistic free form -> FR01 free action
c, lam, kap, v, p = symbols('c lam kap v p', positive=True)
H = c * sqrt(p**2 + lam**2 * kap**2)
ps = lam * kap * v / sqrt(c**2 - v**2)
assert simplify((diff(H, p).subs(p, ps) - v).subs({c: 5, v: 3, lam: 2, kap: 7})) == 0
L = (ps * v - H.subs(p, ps))
target = -c * lam * kap * sqrt(1 - v**2 / c**2)
for vals in ({c: 5, v: 3, lam: 2, kap: 7}, {c: 13, v: 5, lam: 1, kap: 3}):
    assert simplify((L - target).subs(vals)) == 0
assert simplify((L + target).subs({c: 5, v: 3, lam: 2, kap: 7})) != 0
print('PASS F05')

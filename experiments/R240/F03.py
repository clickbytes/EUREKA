"""R240/F03 exact checks: the box, its uniqueness, the positivity control."""
from itertools import product
import sympy as sp

PM = (1, -1)
XY = list(product((0, 1), repeat=2))
h = sp.Rational(1, 2)
box = lambda k: {(a, b, x, y): (1 + k * a * b * (-1) ** (x * y)) * h * h
                 for a, b in product(PM, PM) for x, y in XY}

def nsg(P):
    return all(sum(P[a, b, x, 0] for b in PM) == sum(P[a, b, x, 1] for b in PM) for a in PM for x in (0, 1)) and \
        all(sum(P[a, b, 0, y] for a in PM) == sum(P[a, b, 1, y] for a in PM) for b in PM for y in (0, 1))

def S(P):
    E = {(x, y): sum(a * b * P[a, b, x, y] for a in PM for b in PM) for x, y in XY}
    return E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]

PR = box(1)
assert nsg(PR) and S(PR) == 4 and min(PR.values()) == 0
assert all(PR[a, b, x, y] == (h if (1 - a * b) // 2 == x * y else 0) for a, b, x, y in PR)
assert all(sum(PR[a, b, x, y] for a in PM for b in PM) == 1 for x, y in XY)
# uniqueness
q = {xy: sp.Symbol(f'q{xy[0]}{xy[1]}') for xy in XY}
P = {(a, b, x, y): 0 for a, b in product(PM, PM) for x, y in XY}
for x, y in XY:
    s = (-1) ** (x * y)
    P[1, s, x, y], P[-1, -s, x, y] = q[x, y], 1 - q[x, y]
eqs = [sum(P[a, b, x, 0] - P[a, b, x, 1] for b in PM) for a in PM for x in (0, 1)]
eqs += [sum(P[a, b, 0, y] - P[a, b, 1, y] for a in PM) for b in PM for y in (0, 1)]
assert sp.solve(eqs, list(q.values()), dict=True) == [{v: h for v in q.values()}]
bad = box(2)
assert nsg(bad) and S(bad) == 8 and min(bad.values()) < 0
# negative control: a signalling table is detected
sig = {k: 0 for k in PR}
for x, y in XY:
    sig[1, (-1) ** x, x, y] = 1
assert not nsg(sig)
print('PASS R240/F03')

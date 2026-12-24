"""R240/F01 exact checks: local bound and one countermodel per premise."""
from fractions import Fraction as Fr
from itertools import product

PM, XY = (1, -1), list(product((0, 1), repeat=2))
h = Fr(1, 2)

def S(E):
    return E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]

# A model: w(x,y) = {lam: weight}, r(x,y,lam) = {(a,b): prob}; None = no click.
def margin(dist, i):
    out = {}
    for k, v in dist.items():
        out[k[i]] = out.get(k[i], 0) + v
    return {k: v for k, v in out.items() if v}

def premises(w, r, lams):
    bad = set()
    if any(v < 0 for xy in XY for v in w(*xy).values()) or any(
            v < 0 for xy in XY for l in lams for v in r(*xy, l).values()):
        bad.add('POS')
    for xy in XY:
        assert sum(w(*xy).values()) == 1
        for l in lams:
            assert sum(r(*xy, l).values()) == 1
    if any(o is not None and abs(o) > 1 for xy in XY for l in lams for k, v in r(*xy, l).items() if v for o in k):
        bad.add('BIN')
    for l in lams:
        if any(margin(r(x, 0, l), 0) != margin(r(x, 1, l), 0) for x in (0, 1)):
            bad.add('PIN')
        if any(margin(r(0, y, l), 1) != margin(r(1, y, l), 1) for y in (0, 1)):
            bad.add('PIN')
        for xy in XY:
            d = r(*xy, l); pa, pb = margin(d, 0), margin(d, 1)
            if any(d.get((a, b), 0) != pa[a] * pb[b] for a in pa for b in pb):
                bad.add('OIN')
    if any({k: v for k, v in w(*xy).items() if v} != {k: v for k, v in w(0, 0).items() if v} for xy in XY):
        bad.add('SET')
    if any(None in k for xy in XY for l in lams if w(*xy).get(l) for k, v in r(*xy, l).items() if v):
        bad.add('RUN')
    return bad

def correlators(w, r):
    E = {}
    for xy in XY:
        num = den = 0
        for l, q in w(*xy).items():
            for (a, b), p in r(*xy, l).items():
                if a is not None and b is not None:
                    num += q * p * a * b; den += q * p
        E[xy] = Fr(num) / den
    return E

def det(a, b):
    return {(a, b): 1}

# 1. The bound: S_lambda is affine in each of A0,A1,B0,B1, so vertices suffice.
vals = [a0 * (b0 + b1) + a1 * (b0 - b1) for a0, a1, b0, b1 in product(PM, repeat=4)]
assert max(vals) == 2 and min(vals) == -2
grid = [Fr(k, 3) for k in range(-3, 4)]
assert max(abs(a0 * (b0 + b1) + a1 * (b0 - b1)) for a0, a1, b0, b1 in product(grid, repeat=4)) == 2

u = {1: h, -1: h}
uni = lambda x, y: u
models = {
    'PIN': (uni, lambda x, y, s: det(s, s * (-1) ** (x * y)), [1, -1]),
    'OIN': (lambda x, y: {0: 1}, lambda x, y, l: {(a, b): Fr(1 + a * b * (-1) ** (x * y), 4)
                                                  for a in PM for b in PM}, [0]),
    'SET': (lambda x, y: {(x, 1): h, (x, -1): h},
            lambda x, y, l: det(l[1], l[1] * (-1) ** (l[0] * y)), list(product((0, 1), PM))),
    'RUN': (lambda x, y: {l: Fr(1, 4) for l in product((0, 1), PM)},
            lambda x, y, l: det(l[1] if x == l[0] else None, l[1] * (-1) ** (l[0] * y)),
            list(product((0, 1), PM))),
}
strat = list(product(PM, repeat=4))
Sl = lambda t: t[0] * (t[2] + t[3]) + t[1] * (t[2] - t[3])
signed = {t: Fr(3, 16) if Sl(t) == 2 else Fr(-1, 16) for t in strat}
models['POS'] = (lambda x, y: signed, lambda x, y, t: det(t[x], t[2 + y]), strat)
for name, (w, r, lams) in models.items():
    assert premises(w, r, lams) == {name}, (name, premises(w, r, lams))
    assert S(correlators(w, r)) == 4, name
# POS model: observed probabilities are nonnegative.
for x, y in XY:
    obs = {}
    for t, q in signed.items():
        obs[t[x], t[2 + y]] = obs.get((t[x], t[2 + y]), 0) + q
    assert obs == {(a, b): Fr(1 + a * b * (-1) ** (x * y), 4) for a in PM for b in PM}
# RUN model: detection rates.
assert all(sum(Fr(1, 4) for l in product((0, 1), PM) if l[0] == x) == h for x in (0, 1))
w, r, l = (lambda x, y: {0: 1}), (lambda x, y, l: det(2, 2)), [0]
assert premises(w, r, l) == {'BIN'} and S(correlators(w, r)) == 8

# 2. Fine: stochastic local model equals a deterministic one (arbitrary rationals).
rho = [Fr(1, 3), Fr(2, 3)]
pa = [[Fr(1, 5), Fr(3, 4)], [Fr(2, 7), Fr(1, 2)]]   # P(a=1|x,lam)
pb = [[Fr(5, 6), Fr(1, 9)], [Fr(1, 4), Fr(4, 5)]]
p = lambda q, o: q if o == 1 else 1 - q
for x, y in XY:
    for a, b in product(PM, PM):
        lhs = sum(rho[k] * p(pa[k][x], a) * p(pb[k][y], b) for k in (0, 1))
        rhs = sum(rho[k] * p(pa[k][0], t[0]) * p(pa[k][1], t[1]) * p(pb[k][0], t[2]) * p(pb[k][1], t[3])
                  for k in (0, 1) for t in strat if t[x] == a and t[2 + y] == b)
        assert lhs == rhs
# Negative control: a factorizable model is not flagged and cannot reach 4.
ok = (uni, lambda x, y, s: det(s, s), [1, -1])
assert premises(*ok) == set() and S(correlators(*ok[:2])) == 2
print('PASS R240/F01')

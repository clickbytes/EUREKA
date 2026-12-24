"""F01: the balance beta Q = -dS_S + I + D, exact, and its form for a correlated start."""
from itertools import product
from common import *

s, q = R(2, 7), R(1, 5)                    # memory bias, bath excitation
x = ln((1 - q) / q)                        # beta*E of the bath bit
g = bern(q)
states = list(product((0, 1), (0, 1)))     # (memory, bath)
checked = 0
from itertools import permutations
for image in permutations(states):         # every MES map of two bits
    P0 = {a: bern(s)[a[0]] * g[a[1]] for a in states}
    P1 = {b: P0[a] for a, b in zip(states, image)}
    pm = [marg(P1, 0).get((k,), 0) for k in (0, 1)]
    pb = [marg(P1, 1).get((k,), 0) for k in (0, 1)]
    dS = H(pm) - H(bern(s))
    I = H(pm) + H(pb) - H(list(P1.values()))
    bQ = x * (pb[1] - q)                   # heat INTO the bath
    assert zero(bQ - (-dS + I + D(pb, g)))
    assert val(I) >= -1e-40 and val(D(pb, g)) >= -1e-40 and val(bQ + dS) >= -1e-40
    checked += 1
    if not zero(I + D(pb, g)):
        assert not zero(bQ - (-dS))        # negative control: equality is false
        assert not zero(bQ - (dS + I + D(pb, g))) or zero(dS)   # wrong sign of dS
assert checked == 24

# correlated start with canonical bath marginal: beta Q = S(S|B)_0 - S_S' + I' + D'
P0 = {(0, 0): R(1, 2) * (1 - q), (1, 0): R(1, 2) * (1 - q), (0, 1): 0, (1, 1): q}
P0 = {(0, 0): R(2, 5), (1, 0): R(2, 5), (0, 1): R(1, 20), (1, 1): R(3, 20)}
assert [marg(P0, 1)[(0,)], marg(P0, 1)[(1,)]] == g
for image in permutations(states):
    P1 = {b: P0[a] for a, b in zip(states, image)}
    pm = [marg(P1, 0).get((k,), 0) for k in (0, 1)]
    pb = [marg(P1, 1).get((k,), 0) for k in (0, 1)]
    cond = H(list(P0.values())) - H(g)     # S(S|B) at the start
    I = H(pm) + H(pb) - H(list(P1.values()))
    assert zero(x * (pb[1] - q) - (cond - H(pm) + I + D(pb, g)))
print("F01 ok")

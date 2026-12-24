"""F02: fibre bound for a fixed device, single runs, unequal wells, hidden entropy."""
from itertools import permutations, product
from sympy import exp, log, N
from common import *

# fibre bound, saturated by the full swap of the memory with a bath bit
for q in (R(1, 3), R(1, 7), R(2, 9)):
    x = ln((1 - q) / q)
    s_out = H(bern(q))                     # same output state for both inputs
    Q0, Q1 = x * (0 - q), x * (1 - q)      # beta Q for input 0 and input 1
    assert zero(Q0 + s_out + ln(1 - q)) and zero(Q1 + s_out + ln(q))
    assert (1 - q) + q == 1                # sum exp(-(beta Q_m + s')) = 1
    # average heat of the two inputs exceeds ln 2 - s'
    assert val((Q0 + Q1) / 2 - (ln(2) - s_out)) > 0

# single runs: <exp(-beta Q) 1_success> = 1/2 for every permutation device, uniform bit
g = [R(1, 2), R(1, 3), R(1, 6)]            # canonical bath weights, three levels
states = list(product((0, 1), range(3)))
strict = 0
for image in permutations(states):
    runs = [(R(1, 2) * g[b], g[b2] / g[b], x2) for (x, b), (x2, b2) in zip(states, image)]
    assert sum(p * w for p, w, x2 in runs if x2 == 0) == R(1, 2)
    assert sum(p * w for p, w, x2 in runs) == 1
    Ps = sum(p for p, w, x2 in runs if x2 == 0)
    mean = sum(p * (-log(w)) for p, w, x2 in runs if x2 == 0) / Ps
    assert N(mean - log(2 * Ps), 50) >= -1e-40
    if any(x2 == 0 and w > R(1, 2) for p, w, x2 in runs):
        strict += 1                        # a successful run with beta Q < ln 2
assert strict > 0

# biased bit and unequal volumes: bound on heat is H(p) + p ln(g1/g0)
def bound(p, g0, g1):
    return expand(H(bern(p)) + (1 - R(p)) * ln(g0) + R(p) * ln(g1) - ln(g0))
assert zero(bound(R(1, 2), 1, 1) - ln(2))
assert zero(bound(R(1, 2), 4, 1))          # no cost at volume ratio 4 : 1
assert val(bound(R(1, 2), 8, 1)) < 0 < val(bound(R(1, 2), 1, 8))
assert zero(bound(0, 1, 1))                # known bit
# exact negative heat: known bit in a one-state cell, reset into a two-state cell
q = R(1, 5)
x = ln((1 - q) / q)
P0 = {("b", 0): 1 - q, ("b", 1): q}
P1 = {("a0", 0): 1 - q, ("a1", 0): q}      # part of a permutation of {b,a0,a1} x {0,1}
bQ = x * (0 - q)
assert val(bQ) < 0 and val(bQ - (-H([q, 1 - q]))) >= 0

# hidden degree takes the bit: logical reset with no heat, internal entropy rises
states = list(product((0, 1), (0, 1)))     # (logical, hidden)
P0 = {(m, h): R(1, 2) * (1 if h == 0 else 0) for m, h in states}
P1 = {(h, m): v for (m, h), v in P0.items()}
assert sorted(P1.values()) == sorted(P0.values())          # permutation
assert P1[(0, 0)] + P1[(0, 1)] == 1                        # logical value reset
assert zero(H(list(P1.values())) - H(list(P0.values())))   # physical entropy kept
# after review: the single-run average needs a bare memory; hidden-bit map gives 1
hidden = [(R(1, 2), 1, h) for m, h_ in states if h_ == 0 for h in [h_]]
assert sum(p * w for p, w, x2 in hidden if x2 == 0) == 1
# swap into a blank register Y: S(M|Y) = ln 2, RST holds, Q = 0, R = S_S - S(M|Y) rises
P0 = {(0, 0): R(1, 2), (1, 0): R(1, 2)}
P1 = {(y, m): v for (m, y), v in P0.items()}
cond = lambda P: H(list(P.values())) - H(list(marg(P, 1).values()))
assert zero(cond(P0) - ln(2)) and zero(cond(P1))
assert zero((H(list(P1.values())) - cond(P1)) - (H(list(P0.values())) - cond(P0)) - ln(2))
print("F02 ok")

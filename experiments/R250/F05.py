"""F05: measurement, work extraction and erasure in one table; comparison numbers."""
from sympy import symbols, log, N, simplify, Rational as R

s0, s1, E0, E1, L = symbols("s0 s1 E0 E1 L")          # L = ln 2, units of kT
S = [L + s0, L + (s0 + s1) / 2, 2 * L + (s0 + s1) / 2, L + s0]
U = [E0, (E0 + E1) / 2, (E0 + E1) / 2, E0]
dS = [b - a for a, b in zip(S, S[1:])]
Q = [-x for x in dS]                                   # lower bounds on heat
W = [simplify(U[i + 1] - U[i] - dS[i]) for i in range(3)]
F0, F1 = E0 - s0, E1 - s1
dF = (F1 - F0) / 2
assert simplify(Q[0] + (s1 - s0) / 2) == 0 and simplify(Q[2] - L - (s1 - s0) / 2) == 0
assert simplify(W[0] - dF) == 0 and simplify(W[1] + L) == 0 and simplify(W[2] - (L - dF)) == 0
assert simplify(sum(Q)) == 0 and simplify(sum(W)) == 0
assert simplify(W[0] + W[2] - L) == 0                  # measurement + erasure >= kT I
assert simplify(W[2] - L) != 0                         # control: erasure alone is not kT ln 2
for d, meas, erase in ((2 * L, -L, 2 * L), (-2 * L, L, 0), (0, 0, L)):
    sub = {s1: s0 + d}
    assert simplify(Q[0].subs(sub) - meas) == 0 and simplify(Q[2].subs(sub) - erase) == 0
# Gavrilov-Bechhoefer: eta = 2, erase to the larger well
pred = N(log(2) - log(2) / 2)
assert abs(pred - 0.3466) < 1e-3
assert 1 < (pred - 0.25) / 0.07 < 2                    # measured 0.25 +- 0.07
assert abs(0.72 - N(log(2))) < 0.08 and abs(0.71 - N(log(2))) < 0.03
assert (N(log(2)) - 0.25) / 0.07 > 6
print("F05 ok")

"""R295 independent review: own exact checks (no author code, no live register)."""
import sympy as sp

R = sp.Rational
g, s, t, k2, M, c, Q, w = sp.symbols("g s t k2 M c Q w", positive=True)

# F01: author's kinked model h = g (g<1), 2g-1 (g>=1) has rate 1 at weak strength, so WCS fails
assert sp.diff(g + s, s) == 1 != 0
# repair that keeps WCS and NZB: h = -1/g below g=1, -2/g+1 above
def h(x): return -1 / x if x < 1 else -2 / x + 1
def hi(y): return -1 / y if y < -1 else 2 / (1 - y)
P = lambda x, d: hi(h(x) + d)
for x in (R(1, 3), R(3, 2)):
    assert hi(h(x)) == x
    for u, v in ((R(1, 4), R(1, 5)), (R(-2), R(1, 3))):
        assert P(P(x, u), v) == P(x, u + v)
lo, up = -1 / g, -2 / g + 1
assert sp.simplify(1 / sp.diff(lo, g) - g**2) == 0       # beta = g^2 below
assert sp.simplify(1 / sp.diff(up, g) - g**2 / 2) == 0   # beta = g^2/2 above: jump at 1
# NZB holds but no change at g=1
assert (g**2 * (1 - g)).subs(g, 1) == 0

# F02: the three identities, one spectral point at s = w
F = Q / (Q + w)
assert sp.simplify(sp.diff(F, Q) - w / (Q + w) ** 2) == 0
assert sp.simplify(F - Q * sp.diff(F, Q) - F**2) == 0
# PSN model: falls at large Q for M >= m
m, d = sp.symbols("m d", positive=True)
F = 1 + Q / (4 * (Q + m)) - Q / (2 * (Q + m + d))
assert sp.limit(Q**2 * sp.diff(F, Q), Q, sp.oo) == -(m + 2 * d) / 4   # M = m + d
# FAL model: D tends to a nonzero constant
a, kap, mm = sp.symbols("a kap mm", positive=True)
assert sp.limit((1 + a * Q / (Q + mm) - kap * Q) / Q, Q, sp.oo) == -kap

# BOO: the author's potential is photon minus a massive scalar, a boost-invariant exchange
V = (1 - c * k2 / (k2 + M)) / k2
assert sp.simplify(V - (1 / k2 - c / (k2 + M))) == 0
# repair: polarisation coupled to the Coulomb field, V = 1/(k2 (1+chi)) with chi >= 0
chi = c * k2 / ((1 - c) * k2 + M)
assert sp.simplify(1 / (k2 * (1 + chi)) - V) == 0
assert chi.subs({c: R(1, 2), k2: 3, M: 1}) > 0

# F05 arithmetic (values re-read from the abstracts)
assert 58**2 + 43**2 + 30**2 == 6113 and 78**2 < 6113 < 79**2 and 440**2 > 25 * 6113
# --- second round, 2026-12-24 ---
# NOF model: photon response plus a scalar exchange; m2, M2 squared masses
a2, c2, m2, M2 = sp.symbols("a2 c2 m2 M2", positive=True)
F = 1 + a2 * Q / (Q + m2) - c2 * Q / (Q + M2)
assert sp.limit(Q**2 * sp.diff(F, Q), Q, sp.oo) == a2 * m2 - c2 * M2
assert sp.limit(F, Q, 0) == 1 and sp.limit(F, Q, sp.oo) == 1 + a2 - c2
# medium: stationary point of the stated energy, and it is a minimum
D, Pm, x = sp.symbols("D Pm x", positive=True)
H = (D - Pm) ** 2 / 2 + Pm**2 / (2 * x)
P0 = sp.solve(sp.diff(H, Pm), Pm)[0]
assert sp.simplify(P0 - x * (D - P0)) == 0 and sp.diff(H, Pm, 2).is_positive
# missing premise: extended (not point-like) test charges. One photon, relativistic, positive,
# conserved static charge, no other force, yet Q^2 V = f(Q^2)^2 falls
f = M2 / (Q + M2)
assert sp.factor(sp.diff(f**2, Q) + 2 * M2**2 / (Q + M2) ** 3) == 0
# with a charged-matter response the product still falls at large Q
F = (1 + a2 * Q / (Q + m2)) * f**2
assert sp.limit(F * Q**2, Q, sp.oo) == (1 + a2) * M2**2
print("PASS R295 review")

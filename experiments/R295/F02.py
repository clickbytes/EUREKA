"""F02: monotonicity from positive spectral weight, and countermodels (exact)."""
import sympy as sp

Q, s, m, M, a, k, c = sp.symbols("Q s m M a k c", positive=True)  # Q means Q^2
term = Q / (Q + s)
assert sp.simplify(sp.diff(term, Q) - s / (Q + s) ** 2) == 0
assert sp.simplify(term - Q * sp.diff(term, Q) - (Q / (Q + s)) ** 2) == 0   # dF/dlnQ <= F-c0
assert sp.simplify(sp.integrate(Q * s / (Q + s) ** 2 * a / s, (s, 0, sp.oo)) - a) == 0  # logarithm
R = sp.Rational
def d(F, q, sub): return sp.diff(F, Q).subs(sub).subs(Q, q)
# PSN dropped
F = 1 + R(1, 4) * Q / (Q + m) - R(1, 2) * Q / (Q + M)
assert d(F, 10, {m: 1, M: 2}) < 0
# BND dropped
F = 1 + R(1, 2) * Q / (Q + M) + Q / (Q - M)
assert d(F, 3, {M: 1}) < 0
# BOO dropped: medium polarization, chi >= 0 for 0<c<1
k2 = sp.symbols("k2", positive=True)
chi = c * k2 / ((1 - c) * k2 + M)
assert sp.simplify(1 / (1 + chi) - (1 - c * k2 / (k2 + M))) == 0
assert chi.subs({c: R(1, 2), k2: 3, M: 1}) > 0
assert d(1 - c * Q / (Q + M), 1, {c: R(1, 2), M: 1}) < 0
# NOF dropped: photon response plus a scalar exchange (m, M are squared masses)
F = 1 + a * Q / (Q + m) - c * Q / (Q + M)
assert d(F, 100, {a: R(1, 10), m: 1, c: R(1, 2), M: 1}) < 0
# FAL dropped: contact term
F = 1 + a * Q / (Q + m) - k * Q
assert d(F, 1, {a: 1, m: 1, k: 2}) < 0
# PNT dropped: finite-size test charges, Q2 V = f^2 Q2 D
F = (M / (Q + M)) ** 2 * (1 + a * Q / (Q + m))
assert d(F, 10, {M: 1, a: R(1, 10), m: 1}) < 0
# negative control: a positive weight never falls
assert d(1 + Q / (Q + m) + Q / (Q + M), 7, {m: 1, M: 5}) > 0
# imported sign
assert all(11 - R(2, 3) * n > 0 for n in range(17)) and 11 - R(2, 3) * 17 < 0
print("PASS F02")

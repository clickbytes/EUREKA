"""F01: flow, logarithm and countermodels (exact)."""
import sympy as sp

s, t, g0, b, a, c, m, mu = sp.symbols("s t g0 b a c m mu", real=True)
flow = lambda g, x: g / (1 - b * g * x)
assert sp.simplify(flow(flow(g0, s), t) - flow(g0, s + t)) == 0          # composition
assert sp.simplify(sp.diff(flow(g0, s), s) - b * flow(g0, s) ** 2) == 0  # beta = b g^2
assert sp.simplify(sp.diff(1 / flow(g0, s), s) + b) == 0                 # logarithm
# ONG dropped: rotation in (g,h); same g(0), different g(s)
h0 = sp.symbols("h0")
g = g0 * sp.cos(s) + h0 * sp.sin(s)
assert sp.expand(sp.diff(g, s, 2) + g) == 0 and g.subs(s, 0) == g0 and sp.diff(g, h0) != 0
# NOM dropped: rate depends on mu/m, so not a function of g alone
inv = 1 / g0 - b / 2 * sp.log((mu**2 + m**2) / (1 + m**2))
rate = sp.simplify(mu * sp.diff(inv, mu))
assert sp.simplify(rate + b * mu**2 / (mu**2 + m**2)) == 0 and sp.diff(rate, mu) != 0
# DRS dropped: kinked conjugacy composes, keeps beta = g^2 below 1
def h(x): return -1 / x if x <= 1 else 1 - 2 / x
def hi(y): return -1 / y if y <= -1 else 2 / (1 - y)
P = lambda x, d: hi(h(x) + d)
R = sp.Rational
for x in (R(1, 3), R(3, 2)):
    for u, v in ((R(1, 4), R(1, 5)), (R(-2), R(1, 3))):
        assert P(P(x, u), v) == P(x, u + v)
x = sp.symbols("x", positive=True)
assert sp.simplify(1 / sp.diff(-1 / x, x) - x**2) == 0
assert sp.simplify(1 / sp.diff(1 - 2 / x, x) - x**2 / 2) == 0
# WCS dropped
assert sp.simplify(sp.diff(g0 * sp.exp(a * s), s) - a * g0 * sp.exp(a * s)) == 0
w = g0 / sp.sqrt(1 - 2 * c * g0**2 * s)
assert sp.simplify(sp.diff(w, s) - c * w**3) == 0
assert sp.simplify(sp.diff(1 / w, s, 2)) != 0   # 1/g not linear: negative control
print("PASS F01")

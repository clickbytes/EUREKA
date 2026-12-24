"""R220 F02: charges, transformation and the B balance."""
import sympy as sp

K = sp.symbols('K', positive=True)
A, B, v = sp.symbols('A B v')
w = sp.sqrt(1 - K * v**2)
L = -A * w + B
p = sp.diff(L, v); E = sp.simplify(p * v - L)
assert sp.simplify(p - A * K * v / w) == 0
assert sp.simplify(E - (A / w - B)) == 0
m = sp.diff(p, v).subs(v, 0)
assert m == A * K
assert sp.simplify(E.subs(v, 0) - (m / K - B)) == 0
assert sp.simplify(E.subs(v, 0) - m / K) != 0  # negative control: B != 0

# charges boost as claimed (K = 1, exact data)
g_u, u = sp.Rational(5, 4), sp.Rational(3, 5)
gam = lambda s: 1 / sp.sqrt(1 - s**2)
for s in (sp.Integer(0), sp.Rational(5, 13), sp.Rational(-4, 5)):
    sv = (s - u) / (1 - u * s)
    H, P = gam(s), gam(s) * s
    assert sp.simplify(gam(sv) - g_u * (H - u * P)) == 0
    assert sp.simplify(gam(sv) * sv - g_u * (P - u * H)) == 0

# residuals of a general balance
g, V, dE, dP, dB = sp.symbols('gamma u DE Dp DB')
dEp = g * (dE - V * dP) + (g - 1) * dB
dPp = g * (dP - K * V * (dE + dB))
assert sp.expand(dEp.subs({dE: 0, dP: 0}) - (g - 1) * dB) == 0
assert sp.expand(dPp.subs({dE: 0, dP: 0}) + g * K * V * dB) == 0

# network: B must satisfy b^T S = 0
S = sp.Matrix([[-1], [-1], [2]])  # X + Y -> 2 Z
ker = S.T.nullspace()
assert len(ker) == 2
assert all(S.T * b == sp.zeros(1, 1) for b in ker)
full = sp.Matrix([[-1, -2], [2, 1]])  # no conserved count
assert full.T.nullspace() == []
print('PASS R220 F02')

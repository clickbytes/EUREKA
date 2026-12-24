"""R220 F04: composite inertia and open-stress failure."""
import sympy as sp

K, H0 = sp.symbols('K H0', positive=True)
V = sp.symbols('V')
g = 1 / sp.sqrt(1 - K * V**2)
P = K * g * H0 * V
assert sp.diff(P, V).subs(V, 0) == K * H0
# two-body composite, K = 1: M = sum m gamma, not sum m
m, gam, s = 1, sp.Rational(5, 3), sp.Rational(4, 5)
assert gam**2 * (1 - s**2) == 1
H = 2 * m * gam; Ptot = m * gam * s - m * gam * s
assert Ptot == 0 and H != 2 * m
assert H == 2 * m + 2 * m * (gam - 1)
# open radiation subsystem
E0 = sp.symbols('E0', positive=True)
Sig = E0 / 3 * sp.eye(3)
n = sp.Matrix([1, 0, 0])
coef = K * (E0 + (n.T * Sig * n)[0])
assert sp.simplify(coef - sp.Rational(4, 3) * K * E0) == 0 and coef != K * E0
# anisotropic field: momentum not parallel to velocity
W = sp.symbols('W', positive=True)
S = W * sp.Matrix([[0, -1, 0], [-1, 0, 0], [0, 0, 1]])
perp = S * n - (n.T * S * n)[0] * n
assert perp != sp.zeros(3, 1)
print('PASS R220 F04')

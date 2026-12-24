"""Exact controls for R225/F05."""
from sympy import Matrix, Rational, symbols, sqrt, simplify, diff, exp, pi, limit, oo, I

lam, s0, m, a, b, c = symbols('lam s0 m a b c', positive=True)
t = symbols('t', positive=True)
x, x0 = symbols('x x0', real=True)

# restricted Liouville states: the matrix condition and its determinant
g = Matrix([[a, c], [c, b]])
J = Matrix([[0, 1], [-1, 0]])
H = g + I * lam * J / 2
assert simplify(H.det() - (g.det() - lam**2 / 4)) == 0
S = Matrix([[1, t / m], [0, 1]])
assert simplify((S * g * S.T).det() - g.det()) == 0
# negative control: the matrix condition rejects a narrow ensemble
narrow = H.subs({a: Rational(1, 100), b: Rational(1, 100), c: 0, lam: 1})
assert min(narrow.eigenvals()) < 0
# every allowed covariance is a pure one plus a positive matrix
gam = Matrix([[3, 1], [1, 2]])
pure = gam * Rational(1, 2) / sqrt(gam.det())
assert simplify(pure.det() - Rational(1, 4)) == 0
assert all(ev.evalf() > 0 for ev in (gam - pure).eigenvals())

# Bohm trajectories for a free Gaussian
s = sqrt(s0**2 + (lam * t / (2 * m * s0))**2)
rho = exp(-x**2 / (2 * s**2)) / (sqrt(2 * pi) * s)
v = x * diff(s, t) / s
assert simplify(diff(rho, t) + diff(rho * v, x)) == 0
assert v.subs(t, 0) == 0
p_tof = limit(m * x0 * s / s0 / t, t, oo)
assert simplify(p_tof - lam * x0 / (2 * s0**2)) == 0
spread = simplify(p_tof.coeff(x0) * s0)
assert simplify(spread - lam / (2 * s0)) == 0

# CHSH: all deterministic local assignments give |S| <= 2
vals = [abs(A * B + A * B2 + A2 * B - A2 * B2)
        for A in (1, -1) for A2 in (1, -1) for B in (1, -1) for B2 in (1, -1)]
assert max(vals) == 2 and 2 * sqrt(2) > 2
print('PASS R225/F05')

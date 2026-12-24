"""R256 F01: linearity. Exact checks."""
from sympy import Rational as R, symbols, sqrt, series, diff, limit, gamma, integrate, exp, oo, simplify, solve

x, k, L, s, t, E, eta, e = symbols("x k L s t E eta e", positive=True)
y = symbols("y", real=True)

# two collinear springs: no linear term, no quadratic energy
W = k * (sqrt(L**2 + y**2) - L) ** 2
F = diff(W, y)
assert simplify(series(W, y, 0, 6).removeO() - k * y**4 / (4 * L**2)) == 0
assert simplify(series(F, y, 0, 5).removeO() - k * y**3 / L**2) == 0
assert diff(F, y).subs(y, 0) == 0
# negative control: the same springs prestretched have a linear term
a = symbols("a", positive=True)
Wp = k * (sqrt(a**2 + y**2) - L) ** 2
assert simplify(diff(Wp, y, 2).subs(y, 0) - 2 * k * (1 - L / a)) == 0

# bimodular: one-sided derivatives differ
Ep, Em = 3, 1
assert diff(Ep * y**2 / 2, y, 2) != diff(Em * y**2 / 2, y, 2)
assert diff(Ep * y**2 / 2, y).subs(y, 0) == diff(Em * y**2 / 2, y).subs(y, 0) == 0

# Hertz-type and |e|^{3/2}: zero and infinite stiffness
assert limit(x ** R(3, 2) / x, x, 0) == 0
assert limit(diff(x ** R(3, 2), x, 2), x, 0) == oo

# Maxwell body under a step load
es = s * (1 / E + t / eta)
assert simplify(diff(es, t) - s / eta) == 0 and es.subs(t, 0) == s / E
assert diff(es / s, t) != 0

# double well: second state at small load near 1 + s/2
W2 = y**2 * (1 - y) ** 2
S = diff(W2, y)
assert S.subs(y, 0) == 0 and diff(S, y).subs(y, 0) == 2 and S.subs(y, 1) == 0
assert 1 / diff(S, y).subs(y, 1) == R(1, 2)
assert W2.subs(y, 1) == 0

# Boltzmann compliance for W = kappa x^4/4
kap, kT = symbols("kappa kT", positive=True)
w = exp(-kap * x**4 / (4 * kT))
m2 = integrate(x**2 * w, (x, 0, oo)) / integrate(w, (x, 0, oo))
claim = 2 * gamma(R(3, 4)) / gamma(R(1, 4)) * sqrt(kT / kap)
assert simplify(m2 / claim) == 1
assert simplify(m2 / (2 * claim)) != 1  # negative control
print("F01 ok")

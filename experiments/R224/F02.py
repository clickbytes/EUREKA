"""R224/F02: common origin of mass is neither necessary nor sufficient; O* is sufficient."""
import sympy as sp

z, c = sp.symbols("z"), sp.Symbol("c", positive=True)
a, b, L, v = sp.symbols("a b Lambda v", positive=True)
Om = sp.Function("Omega", positive=True)(z)
Phi = sp.Function("Phi")(z)


def acc(A, N2, h=1):
    """rest-release coordinate acceleration, -c^2 N^2 h^-1 dln(AN)/dz"""
    return sp.simplify(-c**2 * N2 / h * (sp.diff(A, z) / A + sp.diff(N2, z) / (2 * N2)))


N2 = 1 + 2 * Phi / c**2
# not necessary: unrelated constants, and many origins with a common factor
assert sp.simplify(acc(a * L, N2) - acc(b * v, N2)) == 0
assert sp.simplify(acc(a * L * Om, N2) - acc(b * v * Om, N2)) == 0
# not sufficient, model 1: one scale, species metrics
b1, b2, y1, y2, mu = sp.symbols("beta1 beta2 y1 y2 mu", positive=True)
d = acc(y1 * mu, 1 + 2 * (1 + b1) * Phi / c**2) - acc(y2 * mu, 1 + 2 * (1 + b2) * Phi / c**2)
assert sp.simplify(d + (b1 - b2) * sp.diff(Phi, z)) == 0
# not sufficient, model 2: one field, species functions of it
k1, k2, mu0 = sp.symbols("k1 k2 mu0", positive=True)
m = sp.Function("mu", positive=True)(z)
d = acc(y1 * mu0 * (m / mu0) ** k1, N2) - acc(y2 * mu0 * (m / mu0) ** k2, N2)
assert sp.simplify(d + (k1 - k2) * c**2 * N2 * sp.diff(m, z) / m) == 0
# O*: A = y mu gives universality with one metric
assert sp.simplify(acc(y1 * m, N2) - acc(y2 * m, N2)) == 0
# joint failure that cancels: A0/f with metric f^2 g
f = sp.Function("f", positive=True)(z)
assert sp.simplify(acc(1 / f, f**2 * N2, f**2) - acc(sp.Integer(1), N2)) == 0
# negative control: changing only A by f does not cancel
assert sp.simplify(acc(1 / f, N2) - acc(sp.Integer(1), N2)) != 0
print("PASS F02")

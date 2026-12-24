"""R266 F05: exact arithmetic for the separating experiment."""
import sympy as sp

mu, c, p = sp.symbols("mu c p", positive=True)
sr = sp.pi * mu**2 / (c**2 * mu * p)          # pi mu^2/(c^2 l^2), l^2 = mu p
gr = 6 * sp.pi * mu / (c**2 * p)
assert sp.simplify(sr / gr) == sp.Rational(1, 6)
assert abs(sp.Rational(4298, 600) - sp.Rational(716, 100)) < sp.Rational(1, 100)
# S2: e = 0.884649, 12.1 arcmin at f = 1, f = 1.10 +- 0.19
e = sp.Rational(884649, 10**6)
dgr = sp.Rational(121, 10) * sp.pi / (180 * 60)
conv = dgr * (1 + sp.sqrt(1 - e**2)) / (2 * sp.pi)
lo, hi = [((sp.Rational(10, 100) + s * sp.Rational(19, 100)) * conv).evalf(30) for s in (-1, 1)]
assert -sp.Float("0.8e-4") < lo < -sp.Float("0.7e-4") and sp.Float("2.3e-4") < hi < sp.Float("2.5e-4")
# Mercury: advance factor (4 - beta)/3 at gamma = 1
B = sp.symbols("B")
assert sp.solve((4 - B) / 3, B) == [4]
assert sp.solve((4 - B) / 3 - sp.Rational(1, 6), B) == [sp.Rational(7, 2)]
# unconstrained fit, beta - 1 = (-1.43 +- 1.47) 1e-4: both alternatives are >1000 sigma away
for gap in (3, sp.Rational(5, 2)):
    assert gap / sp.Rational(147, 10**6) > 1000
print("PASS R266 F05")

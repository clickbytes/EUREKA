"""R243 F03 exact checks."""
import sympy as sp

x, l, a, th, c, w = sp.symbols("x lambda a theta c omega", positive=True)
J = lambda Z: sp.simplify(-sp.diff(sp.log(Z), x))
zero = lambda e: sp.simplify(e.rewrite(sp.exp)) == 0

q = sp.exp(-l * x)
planck = J(1 / (1 - q))
assert zero(planck - l / (sp.exp(l * x) - 1))
assert sp.limit(x * planck, x, 0) == 1
assert J(1 / x) == 1 / x
# offset
assert zero(J(sp.exp(-l * a * x) / (1 - q)) - (a * l + planck))
# two states
fermi = J(1 + q)
assert zero(fermi - l / (sp.exp(l * x) + 1))
assert sp.limit(fermi, x, 0) == l / 2
# n! weights give Wien's exponential law
n = sp.symbols("n", integer=True, nonnegative=True)
Zp = sp.exp((a / l) * q)
assert sp.simplify(J(Zp) - a * q) == 0
for k in range(5):
    assert sp.series(Zp.subs(q, sp.exp(-l * x)).subs(sp.exp(-l * x), sp.Symbol("y")), sp.Symbol("y"), 0, 6).removeO().coeff(sp.Symbol("y"), k) == (a / l) ** k / sp.factorial(k)
# lambda n^2: density of states in J is J^(-1/2)/2
j = sp.symbols("j", positive=True)
Zs = sp.integrate(j ** sp.Rational(-1, 2) * sp.exp(-x * j), (j, 0, sp.oo))
assert sp.simplify(J(Zs) - 1 / (2 * x)) == 0

# total energy
for D in (1, 2, 3):
    m = sp.symbols("m", positive=True)
    tm = sp.integrate(w**D * l * sp.exp(-m * l * w / th), (w, 0, sp.oo))
    assert sp.simplify(tm - sp.factorial(D) * th ** (D + 1) / (l**D * m ** (D + 1))) == 0
S2 = 4 * sp.pi
tot = 2 * S2 / (2 * sp.pi * c) ** 3 * sp.gamma(4) * sp.zeta(4) * th**4 / l**3
assert sp.simplify(tot - sp.pi**2 * th**4 / (15 * c**3 * l**3)) == 0
# Rayleigh-Jeans total diverges
assert sp.integrate(w**2 * th, (w, 0, sp.oo)) == sp.oo
print("ok F03")

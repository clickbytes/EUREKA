"""R243 F05 exact checks."""
import sympy as sp

x, j = sp.symbols("x j", positive=True)
zero = lambda e: sp.simplify(e) == 0
Jm = lambda Z: sp.together(-sp.diff(Z, x) / Z)

# model 1
Z1 = 1 + sp.exp(-x) / x
assert zero(Jm(Z1) - sp.exp(-x) * (x + 1) / (x * (x + sp.exp(-x))))
assert sp.limit(x * Jm(Z1), x, 0) == 1
assert sp.limit(Jm(Z1) * x * sp.exp(x), x, sp.oo) == 1

# model 2: Laplace transform of (1-e^-J)^4
lap = sum(sp.binomial(4, k) * (-1) ** k / (x + k) for k in range(5))
assert zero(sp.together(lap - 24 / (x * (x + 1) * (x + 2) * (x + 3) * (x + 4))))
Z2 = 1 + 24 / (x * (x + 1) * (x + 2) * (x + 3) * (x + 4))
assert sp.limit(x * Jm(Z2), x, 0) == 1
assert sp.limit(x**6 * Jm(Z2), x, sp.oo) == 120

# atom at zero with a flat continuum: infinite energy (negative control)
Z0 = 1 + 1 / x
assert zero(Jm(Z0) - 1 / (x * (x + 1)))
assert sp.integrate(x * Jm(Z0), (x, 1, sp.oo)) == sp.oo
# no atom: Liouville measure diverges
assert sp.integrate(x**3 / x, (x, 1, sp.oo)) == sp.oo

# moment identity used in the theorem
t = sp.symbols("t", positive=True)
for D in (1, 2, 3):
    assert zero(sp.integrate(t ** (D - 1) * sp.exp(-t * j), (t, 0, sp.oo)) - sp.gamma(D) / j**D)

# stable but not from a state measure
g = sp.exp(-x**2) / x
assert zero(sp.diff(g, x) + sp.exp(-x**2) * (2 + 1 / x**2))
assert sp.limit(x * g, x, 0) == 1

# q-weight tail: power law, not exponential (q = 8, D = 3)
n = sp.symbols("n", integer=True, positive=True)
q = 8
assert sp.limit(x**q * (1 + x / q) ** (-q), x, sp.oo) == q**q

# Wien's exponential cannot match Planck at three equally spaced points
lnP = lambda v: -sp.log(sp.exp(v) - 1)
d2 = sp.N(lnP(sp.Rational(6, 5)) - 2 * lnP(sp.Rational(12, 5)) + lnP(sp.Rational(18, 5)), 30)
assert sp.Rational(195, 1000) < d2 < sp.Rational(197, 1000)
assert d2 / 4 > sp.Rational(48, 1000)
rj = sp.N((sp.exp(sp.Rational(282, 100)) - 1) / sp.Rational(282, 100))
assert 5.5 < rj < 5.7
# review E3: atom at zero and thin density do not make the total finite
Z9 = sp.exp(x**-9)
assert sp.integrate(x**3 * Jm(Z9), (x, 0, 1)) == sp.oo
# one, two, two, ... states
y = sp.exp(-x)
assert zero(Jm((1 + y) / (1 - y)) - 2 * y / (1 - y**2))
# Rubens-Kurlbaum Table II, 51.2 um: the printed formula columns, within 3 percent
c2 = 14387.77 / 51.2  # K
for law, col in ((lambda T: 1 / (sp.exp(c2 / T) - 1), {85: 21.9, 1773: 200}),
                 (lambda T: sp.exp(-c2 / T), {85: 107.5, 1773: 147.5})):
    for T, shown in col.items():
        value = abs(132 * (law(T) - law(293)) / (law(1273) - law(293)))
        assert abs(float(value) / shown - 1) < 0.03
print("ok F05")

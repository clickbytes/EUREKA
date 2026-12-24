"""R243 F04 exact checks."""
import sympy as sp

x, l, m, C, a, m1, m2 = sp.symbols("x lambda m C a m1 m2", positive=True)
zero = lambda e: sp.simplify(e) == 0

f = l / (sp.exp(l * x) - 1)
assert zero(-sp.diff(f, x) - (f**2 + l * f))
assert zero(sp.integrate(1 / (m * (m + l)), m) - (sp.log(m) - sp.log(m + l)) / l)
assert zero((f + l) / f - sp.exp(l * x))
# integration constant survives without the boundary condition
g = l / (sp.exp(l * x - C) - 1)
assert zero(-sp.diff(g, x) - (g**2 + l * g))
assert not zero(g - f)
# pure wave and pure particle
assert zero(-sp.diff(1 / x, x) - (1 / x) ** 2)
p = a * sp.exp(-l * x)
assert zero(-sp.diff(p, x) - l * p)
# independent sum does not reproduce the law
diff = sp.expand(((m1 + m2) ** 2 + l * (m1 + m2)) - (m1**2 + l * m2))
assert zero(diff - (2 * m1 * m2 + m2**2 + l * m1))

# gap model: both limits, not Planck (lambda = 1)
Z = 1 + sp.exp(-x) / x
J = sp.simplify(-sp.diff(sp.log(Z), x))
V = sp.simplify(-sp.diff(J, x))
assert sp.limit(x * J, x, 0) == 1
assert sp.limit(V / J**2, x, 0) == 1
assert sp.limit(V / J, x, sp.oo) == 1
P = 1 / (sp.exp(x) - 1)
assert abs(sp.N((J - P).subs(x, 2), 30)) > sp.Rational(1, 100)
assert abs(sp.N((V - J**2 - J).subs(x, 2), 30)) > sp.Rational(1, 100)
print("ok F04")

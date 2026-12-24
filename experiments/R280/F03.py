"""R280 F03: balance identity, absent spontaneous emission, Rayleigh-Jeans."""
import sympy as sp

# balance holds for any multiplicities and matrix elements (ladder cut at top; exact)
z = sp.symbols("z", positive=True)
g = [1, 3, 2, 4]
blocks = [sp.Matrix(g[n], g[n+1], lambda i, j: sp.Rational(1+i+2*j+n, 3+i)) for n in range(3)]
up = sum(z**(n+1)*(blocks[n].T*blocks[n]).trace() for n in range(3))
dn = sum(z**n*(blocks[n]*blocks[n].T).trace() for n in range(3))
assert sp.simplify(dn - up/z) == 0
assert sp.simplify(dn - up) != 0                          # negative control
# commutator + thermal mode gives Planck occupancy
nbar = sp.summation((1-z)*z**sp.Symbol("m", integer=True, nonnegative=True)*sp.Symbol("m", integer=True, nonnegative=True),
                    (sp.Symbol("m", integer=True, nonnegative=True), 0, sp.oo))
val = nbar.subs(z, sp.Rational(1, 3))
assert sp.simplify(val - sp.Rational(1, 2)) == 0
nb = z/(1-z)
assert sp.simplify(nb/(nb+1) - z) == 0
# A = 0 cannot balance two temperatures
b, B, g1, g2 = sp.symbols("b B g1 g2", positive=True)
q1, q2 = sp.Rational(1, 2), sp.Rational(1, 3)
assert not sp.solve([g1*b - g2*B*q1, g1*b - g2*B*q2], [b, B], dict=True)
# Rayleigh-Jeans expansion
x, A, al = sp.symbols("x A alpha", positive=True)
e = sp.series(g2*sp.exp(-x)*(A*x + B*al) - g1*b*al, x, 0, 2).removeO()
e0, e1 = e.coeff(x, 0), sp.expand(e).coeff(x, 1)
assert sp.simplify(e0 - al*(g2*B - g1*b)) == 0
assert sp.solve(e1, A) == [B*al]
assert sp.simplify(sp.diff(sp.exp(-x)*(B*al*x + B*al), x)) != 0   # not exact at finite T
print("PASS F03")

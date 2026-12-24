"""R269 F05: relations to parents and unit conversion of the two mass bounds."""
import sympy as sp

# A field-strength coupling F_{mu nu} M^{mu nu} is a current d_mu M^{mu nu} with no total charge.
t, x, y, z = sp.symbols("t x y z")
X = [t, x, y, z]
f = [sp.exp(-x**2 - y**2 - z**2) * p for p in (x, y * z, 1 + x, z, x * y, t)]
M = sp.zeros(4, 4)
for (i, j), v in zip([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], f):
    M[i, j], M[j, i] = v, -v
J = [sum(sp.diff(M[m, n], X[m]) for m in range(4)) for n in range(4)]
assert sp.simplify(sum(sp.diff(J[n], X[n]) for n in range(4))) == 0
charge = sp.integrate(sp.expand(J[0]), (x, -sp.oo, sp.oo), (y, -sp.oo, sp.oo), (z, -sp.oo, sp.oo))
assert charge == 0
ctrl = sp.integrate(sp.exp(-x**2 - y**2 - z**2), (x, -sp.oo, sp.oo), (y, -sp.oo, sp.oo), (z, -sp.oo, sp.oo))
assert ctrl != 0

# Reduced Compton wavelengths hbar c / (m c^2); hbar c = 197.3269804 eV nm (CODATA, rounded).
hc = sp.Rational(1973269804, 10**7) * sp.Rational(1, 10**9)      # eV m
photon = hc / sp.Rational(1, 10**18)
graviton = hc / sp.Rational(242, 10**25)
assert sp.Rational(197, 10**0) * 10**9 < photon < sp.Rational(198, 1) * 10**9
assert sp.Rational(81, 10) * 10**15 < graviton < sp.Rational(82, 10) * 10**15
print("PASS R269 F05: matrix checks")

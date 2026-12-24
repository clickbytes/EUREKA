"""R277 F03: exact checks of boosts and the sign of energy (c = 1)."""
import sympy as sp

v = sp.symbols("v", real=True)
g = 1 / sp.sqrt(1 - v**2)
Ep = lambda E, p: g * (E - v * p)

# invariant and sign
E, p = sp.symbols("E p", real=True)
assert sp.simplify(Ep(E, p)**2 - (g * (p - v * E))**2 - (E**2 - p**2)) == 0
assert sp.limit(Ep(1, 2), v, 1, "-") == -sp.oo          # spacelike: unbounded below
assert sp.limit(Ep(2, 1), v, 1, "-") == sp.oo           # timelike future
assert sp.limit(Ep(-2, 1), v, 1, "-") == -sp.oo         # timelike past: unbounded below
assert sp.limit(Ep(1, 1), v, 1, "-") == 0               # null future: floor 0
# tachyon has both signs
assert Ep(1, 2).subs(v, 0) > 0 and Ep(1, 2).subs(v, sp.Rational(3, 4)) < 0

# reversed action: L = +m sqrt(1-u^2)
u, m = sp.symbols("u m", positive=True)
L = m * sp.sqrt(1 - u**2)
P = sp.diff(L, u); En = sp.simplify(u * P - L)
assert sp.simplify(En + m / sp.sqrt(1 - u**2)) == 0
assert sp.simplify(P + m * u / sp.sqrt(1 - u**2)) == 0
d = sp.symbols("d", positive=True)
assert sp.limit(-m / d, d, 0, "+") == -sp.oo and sp.simplify(En**2 * (1 - u**2) - m**2) == 0

# Galilean countermodel: floor negative after any boost
e, w = sp.symbols("epsilon w", positive=True)
assert sp.minimum(m * (v - w)**2 / 2 - e, v, sp.S.Reals) == -e
# offset countermodel
assert sp.limit(m * g - 3 * m, v, 0) == -2 * m
# negative control: without the offset the massive future state has positive minimum
assert (m * g).subs(v, 0) == m
print("PASS R277 F03")

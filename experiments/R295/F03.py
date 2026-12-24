"""F03: models with no change (exact)."""
import sympy as sp

g, s, Q = sp.symbols("g s Q", positive=True)
beta = g**2 * (1 - g)                                   # b != 0 yet fixed point at 1
assert beta.subs(g, 1) == 0 and sp.diff(beta, g, 2).subs(g, 0) == 2
assert beta.subs(g, sp.Rational(1, 10)) > 0             # weak coupling: changes
assert sp.diff(Q / (Q + 1), Q).subs(Q, 1) > 0           # charged matter: not constant
print("PASS F03")

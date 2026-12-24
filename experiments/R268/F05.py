"""R268 F05: exact checks of the separating numbers."""
import sympy as sp

h = sp.symbols('h', positive=True)
c = lambda n: 2*(n//2) if n % 2 == 0 else 2*(n//2 + h)
ratio = [sp.sqrt(c(n)/c(1)) for n in range(1, 5)]
half = sp.Rational(1, 2)
assert [sp.simplify(r.subs(h, half)) for r in ratio] == [1, sp.sqrt(2), sp.sqrt(3), 2]
assert sp.simplify(ratio[1] - 1/sp.sqrt(h)) == 0
assert sp.solve(1/h - 2, h) == [half]
assert sp.simplify(ratio[1].subs(h, sp.Rational(1, 4)) - sp.sqrt(2)) != 0

# thermal part of the mean energy does not depend on h
q = sp.symbols('q', positive=True)             # q = exp(-lambda omega / theta)
Z = 1/(1-q)
mean_n = q*sp.diff(Z, q)/Z
assert sp.simplify(mean_n - q/(1-q)) == 0
assert sp.simplify((h + mean_n) - h - q/(1-q)) == 0

# Grangier et al.: alpha = 0.18 +- 0.06 against alpha >= 1
assert (1 - sp.Rational(18, 100))/sp.Rational(6, 100) > 13
print('F05 ok')

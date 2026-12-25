"""Exact relative speed, current, moment and response controls."""
import sympy as sp

b, w = sp.symbols("b w", real=True)
relative = (b - w)/(1 - b*w)
factor2 = (1 - b*w)**2/((1 - b**2)*(1 - w**2))
assert sp.simplify(factor2*(1 - relative**2) - 1) == 0
assert sp.simplify(factor2.subs(w, b) - 1) == 0
n, R, G = sp.symbols("n R G", positive=True)
density = n*G
current = density*relative
assert sp.simplify((density**2 - current**2).subs(G**2, factor2) - n**2) == 0
assert sp.simplify(R*density/n - R*G) == 0
z, K1, K2 = sp.symbols("z K1 K2", positive=True)
K0 = K2 - 2*K1/z
K3 = K1 + 4*K2/z
assert sp.simplify(2*(K2 - K0)/(K3 - K1) - K1/K2) == 0
efficiency = sp.symbols("efficiency", nonnegative=True)
reading = (efficiency + sp.Rational(1, 2))/(efficiency + 1)
assert reading.subs(efficiency, 0) == sp.Rational(1, 2)
assert reading.subs(efficiency, 1) == sp.Rational(3, 4)
print("R358 relative speed, current, Bessel recurrence ratio and selection OK")

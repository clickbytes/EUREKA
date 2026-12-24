"""F04: exits."""
from fractions import Fraction as Fr
from math import factorial
import sympy as sp

# few molecules
r = Fr(3, 7); m, n = 3, 5
w = [r**k / (factorial(k)*factorial(m-k)*factorial(n-k)) for k in range(m+1)]
for k in range(m):
    assert w[k+1]/w[k] == r*(m-k)*(n-k)/(k+1)
E = lambda f: sum(f(k)*w[k] for k in range(m+1))/sum(w)
assert E(lambda k: k) == r*E(lambda k: (m-k)*(n-k))
assert E(lambda k: k) != r*E(lambda k: m-k)*E(lambda k: n-k)

# quantum gas fugacity inversion
xi, y, eta = sp.symbols('xi y eta')
a = 2**sp.Rational(-3, 2)
inv = y*(1 + eta*a*y)
series = sp.expand((inv - eta*a*inv**2))
assert series.coeff(y, 1) == 1 and sp.simplify(series.coeff(y, 2).subs(eta**2, 1)) == 0
# correction of c^nu for A + B <-> C
t = sp.symbols('t')
yA, yB, yC, eA, eB, eC = sp.symbols('yA yB yC eA eB eC')
ratio = (1+eC*a*t*yC)/((1+eA*a*t*yA)*(1+eB*a*t*yB))    # equals const/(y_C/(y_A y_B))
corr = sp.series(1/ratio, t, 0, 2).removeO().coeff(t, 1)
assert sp.simplify(corr - (-a*(eC*yC - eA*yA - eB*yB))) == 0

# field: local law unchanged when mass is conserved
phi, mA, mB = sp.symbols('phi mA mB', positive=True)
local = sp.exp(-(mA+mB)*phi)/(sp.exp(-mA*phi)*sp.exp(-mB*phi))
assert sp.simplify(local) == 1
print("F04 ok")

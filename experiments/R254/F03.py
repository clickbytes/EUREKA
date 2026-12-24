"""F03 checks: removal models."""
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import solve, mpf

lam, a, b, G, rho, K = sp.symbols('lam a b G rho K', positive=True)

# D dimensions: kinetic ~ lam^1 (massless), flux-law gravity ~ lam^(D-2)
assert sp.limit(a*lam - b*lam**2, lam, sp.oo) == -sp.oo          # D=4: every N
# D=2: X - N X^(2/3) is bounded below for every N
X = sp.symbols('X', positive=True)
crit = sp.solve((a*X - b*X**sp.Rational(2, 3)).diff(X), X)
assert len(crit) == 1 and sp.limit(a*X - b*X**sp.Rational(2, 3), X, sp.oo) == sp.oo

# Nonrelativistic electrons: a X - b X^(1/2) bounded below for every N
assert (a*X - b*sp.sqrt(X)).subs(X, b**2/(4*a**2)) == -b**2/(4*a)
# Hoelder exponent: int n^(4/3) <= (int n)^(1/2) (int n^(5/3))^(1/2)
assert sp.Rational(1, 2)*1 + sp.Rational(1, 2)*sp.Rational(5, 3) == sp.Rational(4, 3)
# M R^3 does not depend on the central density
c = K*5/(8*sp.pi*G)
al = (c**3/rho)**sp.Rational(1, 6)
assert sp.simplify(sp.powsimp(4*sp.pi*al**3*rho*al**3, force=True).diff(rho)) == 0
R, q = solve(('half',))
assert mpf('3.6537') < R.a and R.b < mpf('3.6538')
assert mpf('2.71405') < q.a and q.b < mpf('2.71407')

# No short-range repulsion: int rho^(4/3) <= M^(1-v) (int rho^g)^v with v = 1/(3(g-1))
gam, v = sp.symbols('gamma v', positive=True)
sol = sp.solve([(1 - v) + v*gam - sp.Rational(4, 3)], v)[v]
assert sp.simplify(sol - 1/(3*(gam - 1))) == 0
assert sol.subs(gam, sp.Rational(5, 3)) < 1 and sol.subs(gam, sp.Rational(4, 3)) == 1
# Yukawa: inward field of an interior shell is at most Newton's (wrong side for balance)
x = sp.symbols('x', nonnegative=True)
h = 2*x - (1 + x)*(1 - sp.exp(-2*x))
assert h.subs(x, 0) == 0
assert sp.simplify(h.diff(x) - (1 - (1 + 2*x)*sp.exp(-2*x))) == 0
# Newtonian source rho_rest + u/c^2: the squeeze runs to -infinity
U, M0 = sp.symbols('U M0', positive=True)
assert sp.limit(lam*U - b*lam*(M0 + lam*U)**2, lam, sp.oo) == -sp.oo
# Bosons against fermions: orders of magnitude for m = 2 u
hb, cc, GG, m = 1.054571817e-34, 299792458.0, 6.67430e-11, 2*1.6605390666e-27
import math
coupling = GG*m**2/(hb*cc)
assert 1.8e11 < (1 + 4/(math.pi*coupling))*m < 1.9e11
assert 2.6e12 < (1 + 6*math.pi/coupling)*m < 2.75e12
print('PASS F03')

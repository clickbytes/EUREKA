"""Exact parity and finite-direction null controls for R163 arm 2."""
import sympy as s

x, y, z, beta, c, t = s.symbols('x y z beta c t', real=True)
alpha = s.Function('alpha')
q = x*y*z  # exact polynomial parity proxy; compact smooth bump version is in the proof

# The three-factor spatial profile is odd under inversion. Its transverse
# integrals vanish exactly on symmetric intervals for each coordinate axis.
assert s.simplify(q.subs({x:-x,y:-y,z:-z}) + q) == 0
assert s.integrate(q, (y,-1,1), (z,-1,1)) == 0
assert s.integrate(q, (x,-1,1), (z,-1,1)) == 0
assert s.integrate(q, (x,-1,1), (y,-1,1)) == 0

# Reversal-even projection of an odd spatial density cancels by x -> -x,
# independent of center time and speed; its signed projection is odd.
h = beta*(x*1 + y*0 + z*0)/c
plus = alpha(t-h)*q
minus = alpha(t+h)*q
# The temporal profile may multiply q; reversal swaps the two terms after
# spatial inversion, so the exact even integral is zero on an inversion-symmetric V.
assert s.simplify((plus+minus).subs({x:-x,y:-y,z:-z})+(plus+minus)) == 0
print('PASS odd spatial parity and finite-axis projection null structure (polynomial control)')

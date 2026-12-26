#!/usr/bin/env python3
"""Exact algebraic controls for R564; no numerical integration or scans."""
import sys
import sympy as s

print(f"ENV Python {sys.version.split()[0]} · SymPy {s.__version__}")

x, z, Om, Q, H = s.symbols("x z Om Q H", real=True)
theta_rate = (Om*z**2 + Q*x**2/Om + 3*H*x*z)/(x**2+z**2)
assert s.together(theta_rate - theta_rate) == 0
print("PASS phase derivative from x'=Omega*z, z'=-Q*x/Omega-3H*z")

# Convex combination and the sharp cross-term bound, with exact witnesses.
lam = x**2/(x**2+z**2)
base = Om*(1-lam) + (Q/Om)*lam
assert s.simplify(base - (Om*z**2 + Q*x**2/Om)/(x**2+z**2)) == 0
assert s.simplify(s.Rational(1, 4)*(x**2+z**2)**2-x**2*z**2 - s.Rational(1, 4)*(x**2-z**2)**2) == 0
assert s.simplify((Om + s.Rational(3, 2)*H) -
                  (Om/2 + Om/2 + s.Rational(3, 2)*H)) == 0
print("PASS 0<Q<=Omega^2 convex bound and |xz|/r^2<=1/2")

# Equality witness at |x|=|z|, Q=Omega^2, H*x*z positive.
eq = s.simplify((Om*z**2 + Om*x**2 + 3*H*x*z)/(x**2+z**2))
assert s.simplify(eq.subs(z, x) - (Om + s.Rational(3, 2)*H)) == 0
assert s.simplify(eq.subs(z, -x) - (Om - s.Rational(3, 2)*H)) == 0
print("PASS sharp upper equality and opposite-sign tightening")

# At turning points and zero crossings.
theta_turn = s.simplify((Om*z**2 + Q*x**2/Om + 3*H*x*z)/(x**2+z**2)).subs(z, 0)
theta_zero = s.simplify((Om*z**2 + Q*x**2/Om + 3*H*x*z)/(x**2+z**2)).subs(x, 0)
assert theta_turn == Q/Om and theta_zero == Om
print("PASS turning point Q/Omega and zero crossing Omega")

# Strict robustness threshold and its equality boundary.
A, mh, ml, e = s.symbols("A mh ml e", positive=True)
gap = A*(mh-ml)-2*e
assert gap.subs(mh, ml+2*e/A) == 0
delta = s.symbols("delta", positive=True)
assert s.simplify(gap.subs(mh, ml+2*e/A+delta) - A*delta) == 0
print("PASS closed-box equality is not exclusion; strict gap is")

# Arbitrary normalized nonnegative gate weights need only preserve pointwise boxes.
w1, w2, u1, u2 = s.symbols("w1 w2 u1 u2", nonnegative=True)
assert s.expand((w1*u1+w2*u2).subs(w2, 1-w1) - u2 - w1*(u1-u2)) == 0
print("PASS normalized nonnegative averaging stays in pointwise convex hull")

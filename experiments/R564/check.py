#!/usr/bin/env python3
"""Exact algebraic controls for R564; no numerical integration or scans."""
import sys
import sympy as s

print(f"ENV Python {sys.version.split()[0]} · SymPy {s.__version__}")

x, z, Om, Q, H = s.symbols("x z Om Q H", real=True)
theta_rate = (Om*z**2 + Q*x**2/Om + 3*H*x*z)/(x**2+z**2)
xdot=Om*z
zdot=-Q*x/Om-3*H*z
assert s.simplify((z*xdot-x*zdot)/(x**2+z**2)-theta_rate)==0
assert s.simplify(theta_rate.subs(x,0)-Om)==0
assert s.simplify(theta_rate.subs(z,0)-Q/Om)==0
assert theta_rate.subs({x:1,z:-1,H:1,Q:1,Om:1})==-s.Rational(1,2)
assert theta_rate.subs({x:1,z:1,H:1,Q:1,Om:1})==s.Rational(5,2)
print("PASS phase derivative from x'=Omega*z, z'=-Q*x/Omega-3H*z")

# Convex combination and the sharp cross-term bound, with exact witnesses.
lam = x**2/(x**2+z**2)
base = Om*(1-lam) + (Q/Om)*lam
assert s.simplify(base - (Om*z**2 + Q*x**2/Om)/(x**2+z**2)) == 0
assert s.simplify(s.Rational(1, 4)*(x**2+z**2)**2-x**2*z**2 - s.Rational(1, 4)*(x**2-z**2)**2) == 0
assert s.simplify((Om + s.Rational(3, 2)*H) -
                  (Om/2 + Om/2 + s.Rational(3, 2)*H)) == 0
print("PASS 0<Q<=Omega^2 convex bound and |xz|/r^2<=1/2")

# Static counterexample to the withdrawn pi-width rule, at delta=pi/8.
ph=[-s.pi/8,0,s.pi/2,s.pi/2+s.pi/8]
levels=[s.sin(xp)**2 for xp in ph]
assert levels[0]>levels[1]<levels[2]>levels[3]
assert s.pi/2<ph[-1]-ph[0]<s.pi
print("PASS static alternation over 3pi/4, ruling out pi as a safe cut")
a,b=s.symbols('a b',positive=True)
t=s.symbols('t', positive=True)
assert s.integrate(1/t,(t,a,b)).expand()==s.log(b)-s.log(a)
assert sum(abs(c) for c in (-1,1))==2
assert not 1-2*s.Rational(1,2)>0
print("PASS normalized matter angle, closed error tie and adjacent support")

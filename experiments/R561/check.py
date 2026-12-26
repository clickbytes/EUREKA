#!/usr/bin/env python3
"""Exact local controls for R561; not a proof of the universal conjecture."""
import sympy as s

x, p, r = s.symbols('x p r', real=True)
I = s.integrate(s.sin(x)**4 * (s.sin(x)**2 - s.Rational(1, 2)), x)
lo, hi = -s.pi/4, s.pi/3
integral = s.simplify(I.subs(x, hi) - I.subs(x, lo))

# R554 contrasts, applied to four arbitrary symbolic readings.
y1, y2, y3, y4 = s.symbols('y1 y2 y3 y4', real=True)
d0 = y1-y2
d1 = s.Rational(3,2)*d0-s.Rational(9,16)*(y1-y3)
d2 = (y1-y4)/4-s.Rational(5,4)*d0+2*d1
assert s.Matrix([d0,d1,d2]).jacobian([y1,y2,y3,y4]) == s.Matrix([
    [1,-1,0,0], [s.Rational(15,16),-s.Rational(24,16),s.Rational(9,16),0],
    [s.Rational(14,16),-s.Rational(28,16),s.Rational(18,16),-s.Rational(4,16)]])

# Direct R555/R559 trigonometric kernel and positive common-density control.
kernel = s.sin(p*r)**2/r**2
identity = s.simplify(kernel-(1-s.cos(2*p*r))/(2*r**2))
assert identity == 0
# With the same profile at all gates, the gate-weighted moments are positive.
# This exact rational control is the R554 two-node record (z=1/4,3/4).
moments = (s.Rational(1,8),s.Rational(1,16),s.Rational(5,128))
assert moments[0]*moments[2]-moments[1]**2 == s.Rational(1,1024)

print('PASS R554 contrast coefficient identity')
print('PASS direct trigonometric kernel identity')
print('PASS exact positive two-node determinant control = 1/1024')
print('development interval integral F(pi/3)-F(-pi/4) =', integral)
print('integral sign is not a universal interval theorem')
print('INCOMPLETE: arbitrary independent profile perturbations and amplitude-free exclusion')

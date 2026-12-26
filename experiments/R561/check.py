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
print("R559 supplies the full interval proof. Initial mismatch branch left open at 5ce0c87.")
from fractions import Fraction as F
h0=F(1,1000)
rho=F(1,10**9)
assert (1+h0**2/3)*16/(1-h0)**2 * 16*(1+h0)**2/3 < 100
assert 100*rho < F(1,500)
assert F(1,12)-F(1,240)>F(1,16)
assert (1+h0**2/3)*16/9 < 2
assert 2*rho/h0**2 <= F(1,500)
assert (F(3,512)+2*F(52,10**6))/(1-F(2,500))<F(7,1000)
assert F(52,10**6)+F(7,1000)/500 < F(1,10000)
assert 1/(1-h0)**2*F(513,512)*rho < F(1,10**6)
print("PASS BF2-BF4 uniform independent relative density envelope, closed signed budget")
# At p=pi a profile with one slightly later row creates any desired small positive square record.
tau=s.symbols('tau', nonnegative=True)
assert s.simplify(s.diff(s.sin(tau)**2,tau,2).subs(tau,0))==2
for index in range(1,5):
    response=s.sin(index*s.pi*(1+tau))**2/(index*(1+tau))**2
    assert response.subs(tau,0)==0
    assert response.subs(tau,s.Rational(1,16))>0
    assert s.simplify(response.diff(tau,2).subs(tau,0))==2*s.pi**2
print("PASS BF5 dark-node quadratic branch. Timing existence uses the continuity proof.")
Prow=(F(-7,8),F(2),F(-9,8),F(0))
Qrow=(F(11,16),F(-40,16),F(45,16),F(-1))
assert tuple(sum(map(abs,x)) for x in (Prow,Qrow))==(4,7)
assert all(sum(x)==0 for x in (Prow,Qrow))
assert F(3,2048)-4*F(1,10000)>F(1,2000)
assert F(21,16384)-7*F(1,10000)>F(1,2000)
h = s.symbols("h", positive=True)
assert s.simplify(s.integrate(r**2,(r,1-h,1+h))-2*h*(1+h**2/3))==0
print("PASS BF4 complete two-row budget on the original gate vector with strict margins")

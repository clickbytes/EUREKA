"""Exact finite-tilt contrast, fourth-order coefficient, remainder, and noise."""
import sympy as s
x,h,M,B,J,eps=s.symbols('x h M B J eps', real=True, nonnegative=True)
F=(1-x/2)/s.sqrt(1-x)
assert s.simplify(s.diff(F,x).subs(x,0))==0
assert s.simplify(s.diff(F,x,2).subs(x,0)/2-s.Rational(1,8))==0
assert s.simplify(s.diff(F,x,3)-3*(x+4)/(16*(1-x)**s.Rational(7,2)))==0
Agen=(B-J*x/2)/s.sqrt(1-x)
assert s.simplify(s.diff(Agen,x,3)-3*(10*B+J*x-6*J)/(16*(1-x)**s.Rational(7,2)))==0
# Contrast weights rest, h, 2h cancel constant and x terms, retain 12 h^4 C4.
contrast=(s.Symbol('a0')+s.Symbol('a2')*(4*h**2)+s.Symbol('a4')*(4*h**2)**2)-4*(s.Symbol('a0')+s.Symbol('a2')*h**2+s.Symbol('a4')*h**4)+3*s.Symbol('a0')
assert s.expand(contrast-12*s.Symbol('a4')*h**4)==0
# Compensated model A=M+J F(beta^2), C4=J/8, so estimator is unbiased through order 4.
assert s.simplify(12*(J/s.Integer(8))*h**4*2/(3*h**4)-J)==0
# Taylor remainder bound uses K=max F''' on [0,4h²], h<1/2.
K=3*(4*h**2+4)/(16*(1-4*h**2)**s.Rational(7,2))
Rbound=s.factor((K*((4*h**2)**3+4*h**6)/6)*(2/(3*h**4)))
assert Rbound==s.factor(s.Rational(68,9)*K*h**2)
# Independent errors on A0,A(h),A(2h): contrast weights 3,-4,1 -> 8 eps;
# J estimator multiplies by 2/(3h^4).
assert 8*eps*2/(3*h**4)==s.Rational(16,3)*eps/h**4
# Exact one-tilt compensated inversion, no Taylor remainder.
assert s.simplify(2*s.sqrt(1-x)*(J*F-J)/(1-s.sqrt(1-x))**2-J)==0
print('PASS quartic coefficient, finite contrast, Taylor remainder and matched-error gains')

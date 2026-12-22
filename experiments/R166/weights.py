"""Exact R166 finite-weight and error controls."""
import sympy as s
from sympy import Rational as Q
t,x=s.symbols('t x',real=True)
q=(1-t**2)**4
I=s.integrate(q,(t,-1,1))
assert 1/I==Q(315,256)
assert s.integrate(q.diff(t,4)**2,(t,-1,1))==s.factorial(8)*I
assert s.chebyshevt(3,t)==4*t**3-3*t
assert s.sqrt(5)*16*24<860
h,a=Q(1,1000),Q(24,25)
F=(1-x**2/2)/(10*s.sqrt(1-x**2))
assert 4*F.diff(x,3).subs(x,a)>20340
assert s.simplify(F.diff(x,4)-3*(12*x**4+21*x**2+2)/(20*(1-x**2)**Q(9,2)))==0
assert F.diff(x,4).subs(x,a)<447400
assert 20340-4*3*h*447400/2>17655
assert s.integrate(q.diff(t,2),(t,-1,1))==0  # Candidate lower weight vanishes.
L=4*sum((-1)**i*s.binomial(3,i)*F.subs(x,a-i*h) for i in range(4))/h**3
assert L>17655
K=2*1720+Q(9,4)*3440
bias=h*(6*(860+1720)+Q(3,2)*(860+860))
error=Q(1,10**8)*(4*(2/h)**3+3*3440*2/h)
assert K==11180 and bias==Q('18.06') and error==Q('320.2064')
assert 17655-K-bias-2*error>5800
print("PASS temporal weights, k=3 paired finite record, gap > 5800 J in scaled contrast")

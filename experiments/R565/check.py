"""Chebyshev alternation from two bounded branches of matter-era modes."""
from fractions import Fraction as F
import sympy as sp

x,v,d,N,t,om=sp.symbols('x v d N t omega',real=True)
n=sp.symbols('n',integer=True,positive=True)
alpha=n*sp.pi+sp.pi/4
for m,sign in ((1,1),(3,-1)):
    assert sp.trigsimp(2*sp.sin(m*(alpha+x/2))**2-1-sign*sp.sin(m*x))==0
    q=sp.sin(m*om*t)/t
    assert sp.simplify(sp.diff(q,t,2)+2*sp.diff(q,t)/t+m*m*om**2*q)==0
    assert sp.limit(q,t,0)==m*om
print("PASS BJ1 both regular matter modes and the common phase")
b=(1-2*v-d**2/2)/(3+2*v-27*d**2/2)
c3=(27*b-1)/6
assert sp.cancel(1-3*b-2*v*(1+b)+3*c3*d**2)==0
P=sp.sin(x)-b*sp.sin(3*x)
Q=P-2*v*(1+b)*x-(1+b)*v**2*x**2-c3*(x**3-3*d**2*x)+(1+b)*v**2*x**2
assert all(sp.cancel(Q.diff(x,i).subs(x,0))==0 for i in range(5))
print("PASS BJ2 exact derivative matching, free zero and surviving cubic term")
h=F(1,20)
U=F(41,20)
beta=F(1,1000)
dmax=F(1,100)
lo=(1-2*beta-dmax**2/2)/(3+2*beta)
hi=1/(3-27*dmax**2/2)
assert F(3,10) < lo < hi < F(7,20)
assert (27*F(3,10)-1)/6>1
f=lambda q:q**3-3*q
assert f(2-h)>F(3,2) and max(f(1-h),f(1+h))<-F(3,2)
assert [f(z) for z in (-2,-1,1,2)]==[-2,2,-2,2]
print("PASS BJ3 cubic signs on full intervals, both middle edges")
decay=(1+F(7,20))*U**2/16
remainder=(1+F(7,20)*3**5)*U**5*dmax**2/120
margin=(F(3,2)-decay-remainder)/(1+U*beta*dmax)**2
assert margin>F(11,10)
assert (1+F(7,20))/(1-U*beta*dmax)**2<2
assert 4*dmax+F(1,10)*dmax < F(1,20)
assert U*dmax*beta < F(1,1000)
assert 3*F(41,20)*dmax+2*U*dmax*beta/(1-U*dmax*beta)<1
print("PASS BJ4 interval margins for all supported weights and the competing rotation")
assert 2*F(1,8)<F(1,2)
assert F(1,1)/(1+F(2,1000))>F(9,10)
assert 2*F(1,8)<F(9,20)
assert F(1,10000)**2*16<=F(1,10000)<=dmax
print("PASS BJ5 fractional response, two closed budgets, nonempty timing interval")

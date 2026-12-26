"""Finite two-regular-mode certificate in rational dimensionless budgets."""
from fractions import Fraction as F
import sympy as sp

p = sp.symbols("p", positive=True)
r=sp.symbols('r',positive=True)
a,pi=sp.asin(sp.Rational(1,4)),sp.pi
def wave(p):
    return sp.Matrix([(sp.expand_trig(sp.sin(j*p))/j)**2 for j in range(1,5)])
Y=(wave(a)+wave(pi/2)/512).applyfunc(sp.simplify)
D=sp.diag(1,sp.Rational(1,16),sp.Rational(1,16))*sp.Matrix([[1,-1,0,0],[15,-24,9,0],[14,-28,18,-4]])
d=D*Y
assert d==sp.Matrix([sp.Rational(3,512),sp.Rational(9,4096),sp.Rational(129,65536)])
C=sp.Matrix([[1,-2,0],[0,-3,4]])*D
assert C==sp.diag(sp.Rational(1,8),sp.Rational(1,16))*sp.Matrix([[-7,16,-9,0],[11,-40,45,-16]])
assert C*sp.ones(4,1)==sp.zeros(2,1)
assert C*Y==sp.Matrix([sp.Rational(3,2048),sp.Rational(21,16384)])
assert C.applyfunc(abs)*sp.ones(4,1)==sp.Matrix([4,7])
print("PASS BE1 algebraic pair, original-reading signs and absolute budgets",list(Y))

h=F(1,1000)
p1=F(3,10)
p2=F(11,7)
assert p1-p1**3/6>F(1,4)
ave=h*h/3*((1+p1**2)+(1+p2**2)/512)
geo=h*h*16*(p1**4+p2**4/512)
assert ave+geo< F(1,1000000)
assert F(513,512)/(1-h)**2<F(101,100)
j=sp.symbols("j", integer=True, positive=True)
assert sp.simplify(sp.diff(sp.sin(j*p*r)/(j*r),r)+sp.integrate(p**2*j*sp.Symbol("x")*
              sp.sin(j*p*r*sp.Symbol("x")),(sp.Symbol("x"),0,1)))==0
print("PASS BE2 shaped average and square-root range at fixed nonzero duration")
err=F(1,10000)
for margin,weight in zip((F(3,2048),F(21,16384)),(4,7)):
    assert margin-weight*err>F(1,2000)
assert F(1,10**6)+2*F(1,40000)<err
print("PASS BE3 strict signs across all phase lobes with the two error boxes")

Amax=F(1,1000)
assert (1+F(101,100)*Amax)*F(1,20000)/(1-Amax/20000)<F(55,10**6)
delta=F(56,10**6)
assert F(3,512)+2*delta < F(6,1000)
assert ((F(6,512)+2*delta)/(F(3,512)-2*delta)*(1+F(11,10)*Amax)/(1-delta*Amax)) < F(20,9)
z,t=sp.symbols('z t',real=True)
assert sp.expand(1-(1-4*z/3)**2-z*(sp.Rational(8,3)-16*z/9))==0
assert sp.Rational(8,3)-16*sp.Rational(1,4)/9==sp.Rational(20,9)
assert sp.expand((1+h)**2*1024/(1-h)**2) < 1100
assert 1100*F(6,1000)<7
assert F(7,1)/(1-7*Amax)<8
assert F(6,1000)/(1-4*Amax)<F(7,1000)
assert delta+4*Amax*F(7,1000)<err
print("PASS BE4 log exposure and bound-free envelope V<8A, final discrepancy <A/10000")
assert sp.simplify(sp.integrate(sp.sin(t)**4,(t,0,pi))-3*pi/8)==0
assert 4*F(1,1000)<F(1,4)
assert 4*(1-F(1,1000))>3*(1+F(1,1000))
assert F(254,37)>2*F(22,7)
print("PASS BE5 complete-period mass, disjoint supports, illustrative mass ratio")

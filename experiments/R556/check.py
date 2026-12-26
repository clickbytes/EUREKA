"""E-513. Exact identities and rational outward bounds, no phase scan."""
from fractions import Fraction as F
import sympy as sp

D=sp.Matrix([[1,-1,0,0],[15,-24,9,0],[14,-28,18,-4]])
D=sp.diag(1,sp.Rational(1,16),sp.Rational(1,16))*D
Y=sp.Matrix([sp.Rational(1,3),sp.Rational(5,24),sp.Rational(1,9),sp.Rational(5,96)])
m=D*Y
assert m==sp.Matrix([sp.Rational(1,8),sp.Rational(1,16),sp.Rational(5,128)])
assert D*sp.ones(4,1)==sp.zeros(3,1)
e=sp.Matrix([1,-1,1,-1])
assert D*e == sp.Matrix([2,3,4])
q=sp.symbols('q',real=True)
L=sp.Matrix([[q*q,-2*q,1]])*D
assert L.subs(q,sp.Rational(1,2)) == sp.Matrix([[3,-8,9,-4]])/16
assert (L.subs(q,sp.Rational(1,2))*Y)[0] == sp.Rational(1,128)
print("PASS BA1-BA2 zero cancellation, shared signs and exact center gap")

h=F(1,1000)
p=F(11,7)
# Absolute change from the prescribed two-mode point sequence at any gate.
spread = F(10,9)*((1-h)**-2-1)+(p/3+2*p/27)*h
assert spread<F(3,1000)
# Analogous exponentiated log response after dividing by the true baseline.
eta=16*h*h/(1-h)**2
assert eta<F(17,10**6)
assert F(1,8)+2*F(4,1000) < (1-eta)*F(7,50)
alt=16*eta*F(7,50)
assert alt<F(1,20000)
delta=F(3,1000)+F(1,1000)+F(1,20000)
gap=F(1,128)-F(3,2)*delta-(p*h)**2*F(7,50)
assert gap>F(17,10000)
gap -= 4*delta**2/(F(1,8)-2*delta)
assert gap > F(1,1000)
assert D[1,:]-D[0,:]/2 == sp.Matrix([[7,-16,9,0]])/16
assert (p*(1+h))**2<3
print("PASS BA3 continuous profile, no competing amplitude cap, strict slack including mean >1/1000")
r=(sp.sqrt(185)-13)/16
eps=r/8
assert 0<r<sp.Rational(1,25)
assert (sp.Rational(1,2)+3*sp.Rational(1,25))/(1-2*sp.Rational(1,25))<sp.Rational(7,10)
assert all(e[i]*val.subs(q,sp.Rational(7,10))>0 for i,val in enumerate(L))
obs=Y-e*eps
a,b,c=[sp.simplify(x) for x in D*obs]
assert sp.simplify(a*c-b*b)==0
z=sp.simplify(b/a)
assert a>0 and sp.Rational(2,5)<z<sp.Rational(1,2)
assert (L.subs(q,z)*obs)[0].simplify()==0
# Bernstein on [0,7/10] via t=7u/(10+10u) with u>=0.
u=sp.symbols('u', nonnegative=True)
for i,val in enumerate(L):
    assert all(v>=0 for v in sp.Poly(sp.cancel(e[i]*(10+10*u)**2*val.subs(q,7*u/(10+10*u))),u).all_coeffs())
f=sp.Matrix([z,z*(1-z),z*(1-4*z/3)**2,z*(1-z)*(1-2*z)**2])
assert (obs-(obs[0]-a/z)*sp.ones(4,1)-a/z**2*f).applyfunc(sp.simplify)==sp.zeros(4,1)
print("PASS BA4 exact closest regular record, optimal phase coordinate",z,"distance",eps)
xp=sp.symbols("xp",positive=True)
assert sp.simplify(sp.diff(sp.sin(xp)/xp,xp)+sp.integrate(q*sp.sin(q*xp),(q,0,1)))==0
assert sp.integrate(q,(q,0,1))==sp.Rational(1,2)
a0,b0,v=sp.symbols('a0 b0 v', positive=True)
assert sp.expand((a0+b0-v)*v-a0*b0+(a0-v)*(b0-v))==0
assert sp.simplify(a0+b0-2*sp.sqrt(a0*b0)-(sp.sqrt(b0)-sp.sqrt(a0))**2)==0
assert (1+F(1,2000)/(1-h)**2*F(10,9))<F(101,100)
assert F(101,100)*F(1,1200)<F(1,1000)
print("PASS BA5 signed gain envelope and finite gate allowance")

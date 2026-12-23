"""R207/F02. Exact trace, degeneracy, Proca and mixture controls."""
import sympy as s

xi,phi,X,V,Vp,R=s.symbols('xi phi X V Vp R')
T=-X-4*V+xi*(-R*phi**2+6*(X+phi*(Vp+xi*R*phi)))
assert s.expand(T-(6*xi-1)*(X+xi*R*phi**2)-6*xi*phi*Vp+4*V)==0
assert T.subs(xi,0)==-X-4*V
assert s.expand(T.subs(xi,s.Rational(1,6))-phi*Vp+4*V)==0
kap=s.symbols('kappa',positive=True)
F=1/kap-xi*phi**2
assert F.subs({xi:s.Rational(1,6),phi:s.sqrt(6/kap)})==0
assert (F+6*xi**2*phi**2).subs({xi:s.Rational(1,6),phi:s.sqrt(6/kap)})==1/kap
# Null gradient solution of the scalar equation fails the tensor equation.
q=s.Matrix([1,1,0,0])
eta=s.diag(-1,1,1,1)
rhs=(1-2*s.Rational(1,6))*q*q.T
assert (eta*rhs).trace()==0 and rhs[0,0]==s.Rational(2,3)
# m=3, k=4, omega=5. Contravariant Proca components in t,x.
t,x=s.symbols('t x',real=True)
u,v=s.cos(5*t-4*x),s.cos(5*t+4*x)
A0,Ax=s.Rational(4,5)*(u+v),u-v
assert s.diff(A0,t)+s.diff(Ax,x)==0
for h in (A0,Ax):
    assert s.expand(s.diff(h,x,2)-s.diff(h,t,2)-9*h)==0
trace=9*(A0**2-Ax**2)
assert trace.subs({t:0,x:0})==s.Rational(576,25)
assert trace.subs({t:s.pi/10,x:s.pi/8})==-36
# Opposite waves, unit transverse area, averages over x and t.
def mean(y):
    return s.integrate(y,(x,0,s.pi/2),(t,0,2*s.pi))/s.pi**2
for field,expected in [(10*s.sqrt(2)*s.cos(3*t)/3,-100),(2*u+2*v,-36)]:
    ft,fx=s.diff(field,t),s.diff(field,x)
    assert mean((ft**2+fx**2+9*field**2)/2)==100
    assert mean(-ft*fx)==0
    assert mean(-9*field**2)==expected
assert s.Rational(-100-36,200)==-s.Rational(17,25)
print("PASS F02 nonminimal tensor, trace-insufficient zero, Proca signs and equal records")

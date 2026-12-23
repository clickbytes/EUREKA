"""E-035. Warm null and derivative information, equilibrium, anisotropy."""
import sympy as s
T,n,a,N,r,w,R=s.symbols('T n a N r w R',positive=True)
x,l=s.symbols('x l',real=True)
C=s.Function('C')(T,x)
F=n**2+n*C
P=n*F.diff(n)-F
mu=F.diff(n)
S=-F.diff(T)
E=F+T*S
def zero(y):
    assert s.simplify(y)==0,y
zero(P-n**2)
zero(E.diff(T)+T*n*C.diff(T,2))
zero(-S/n-C.diff(T))
zero(F.diff(x)/n-C.diff(x))
zero(E+P-T*S-n*mu)
for var in (n,T):
    zero(P.diff(var)-n*mu.diff(var)-(S if var==T else 0))
for k in (s.Rational(1,10),s.Rational(3,20)):
    B=n**2-k*n*T**2/2
    zero(n*B.diff(n)-B-n**2)
    zero(-B.diff(T)-k*n*T)
    zero(-T*B.diff(T,2)-k*n*T)
eta=s.Rational(1,100000)
D=eta*(T*(T-1)*(T-2))**3
for t in range(3):
    for j in range(3):
        assert D.diff(T,j).subs(T,t)==0
assert D.subs(T,s.Rational(1,2))!=0 and 42*eta<s.Rational(1,10)
assert s.limit(s.diff(-(T-1)**s.Rational(3,2),T,2),T,1,dir='+')==-s.oo
# Static hydrostatic balance at constant density, lapse and nonconstant T.
temp=1+r
entropy=n*a*temp
chem=2*n-a*temp**2/2
zero(entropy*temp.diff(r)+n*chem.diff(r))
zero((temp*N).diff(r)-N)
zero((chem*N).diff(r)+N*a*temp)
# Pressure gradient and Klein without Tolman on a zero-entropy interval.
assert (2*n*N).diff(r)==0
zero(s.integrate(2*l*r**2/(r*w),(r,0,R))-l*R**2/w)
for B,expected in [(0,-1),(T,0)]:
    curl=s.diff(B,T)-s.diff(x,x)
    assert s.integrate(curl,(x,0,1),(T,1,2))==expected
print('PASS F03 caloric shifts, positive models, smooth aliases, missing derivative, hydrostatic nonconverse and loop signs')

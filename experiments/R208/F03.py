"""R208/F03. Exact Pauli identities and readout controls without evolution simulation."""
import sympy as s

a,delta,t=s.symbols('a delta t', real=True)
I=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
R=s.cos(a/2)*I-s.I*s.sin(a/2)*Y
G=delta*Z-Y
def zero(M):
    assert all(s.trigsimp(x)==0 for x in M)
zero(R*Z*R.H-s.cos(a)*Z-s.sin(a)*X)
zero(s.I*R.diff(a)+R*G/2-delta*R*Z/2)
assert G*G==(1+delta**2)*I
assert R.subs(a,2*s.pi)==-I
u=s.sqrt(1+delta**2)
W=s.cos(u*a/2)*I-s.I*s.sin(u*a/2)*G/u
zero(s.I*W.diff(a)-G*W/2)
assert W.subs(a,0)==I
amp=-W[1,0].subs(a,2*s.pi)
assert s.simplify(amp*s.conjugate(amp)-s.sin(s.pi*u)**2/u**2)==0
assert s.simplify(amp.subs(delta,s.sqrt(5)/2)**2)==s.Rational(4,9)
assert amp.subs(delta,s.sqrt(3))==0
psi=s.Matrix([1,s.exp(s.I*a)])/s.sqrt(2)
for Pauli,expected in [(X,s.cos(a)),(Y,s.sin(a))]:
    assert s.simplify(s.expand_complex((psi.H*Pauli*psi)[0])-expected)==0
assert s.integrate(1+s.sin(s.pi*t/2)**2,(t,0,2))==3
# Pell recurrence under multiplication by 3+2 sqrt(2).
p,q=s.symbols('p q')
assert s.expand((3*p+4*q)**2-2*(2*p+3*q)**2)==p**2-2*q**2
print("PASS F03 spinor equation, full turn, transition and null examples, Ramsey and histories")

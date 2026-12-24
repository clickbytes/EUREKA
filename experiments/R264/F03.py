import sympy as sp
from sympy.physics.quantum import TensorProduct as T
X=sp.Matrix([[0,1],[1,0]]);Y=sp.Matrix([[0,-sp.I],[sp.I,0]]);Z=sp.diag(1,-1);I=sp.eye(2)
psi=sp.Matrix([1,sp.I])/sp.sqrt(2); xi=sp.Matrix([1,0]); Psi=T(psi,xi)
nrm=lambda v:sp.sqrt(sp.simplify((v.H*v)[0]))
P=T(I,xi)
def data(U,M):
    N=U.H*T(I,M)*U-T(Z,I); D=U.H*T(X,I)*U-T(X,I)
    return nrm(N*Psi),nrm(D*Psi),sp.simplify(P.H*N*P),sp.simplify(P.H*D*P),N,D
CNOT=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
c2=abs((psi.H*(Z*X-X*Z)*psi)[0])/2; assert c2==1
e,h,Nb,Db,N,D=data(CNOT,Z); assert e==0 and h==sp.sqrt(2) and Nb==sp.zeros(2) and Db==-X and e*h<c2
e,h,Nb,Db,*_=data(sp.eye(4),sp.eye(2)); assert h==0 and e==sp.sqrt(2) and Db==sp.zeros(2) and Nb==I-Z
# operator identity behind Ozawa, for a generic rotation
t=sp.symbols('t',real=True)
U=CNOT*T(sp.Matrix([[sp.cos(t),-sp.sin(t)],[sp.sin(t),sp.cos(t)]]),I)
N=U.H*T(I,Z)*U-T(Z,I); D=U.H*T(X,I)*U-T(X,I); com=lambda a,b:a*b-b*a
assert sp.simplify(T(com(Z,X),I)+com(N,D)+com(N,T(X,I))+com(T(Z,I),D))==sp.zeros(4)
# worst-case bound: saturating POVM
r=1/sp.sqrt(2)
E={(a,b):(I+(a*X+b*Z)*r)/4 for a in (1,-1) for b in (1,-1)}
assert sum(E.values(),sp.zeros(2))==I
for M in E.values(): assert all(sp.simplify(ev)>=0 for ev in M.eigenvals())
C=sum((a*M for (a,b),M in E.items()),sp.zeros(2)); Dp=sum((b*M for (a,b),M in E.items()),sp.zeros(2))
assert C==X*r and Dp==Z*r
assert sp.simplify((1-r)*2-(2-sp.sqrt(2)))==0
# constraint identity
m={k:sp.Symbol('m%d'%i) for i,k in enumerate(E)}
c=sum(a*m[a,b] for a,b in E); d=sum(b*m[a,b] for a,b in E)
assert sp.expand(c+d-2*(m[1,1]-m[-1,-1]))==0 and sp.expand(c-d-2*(m[1,-1]-m[-1,1]))==0
# negative control: the sharp pair c=x,d=z violates joint measurability
x=sp.Matrix([1,0]);z=sp.Matrix([0,1]); assert nrm(x+z)+nrm(x-z)>2
# symmetric feasible points never beat 1-1/sqrt2
for u in [sp.Rational(k,20) for k in range(-14,15)]:
    for v in [sp.Rational(k,20) for k in range(-14,15)]:
        if sp.sqrt(2)*(abs(u+v)+abs(u-v))<=2:
            assert (1-u)**2+v**2>=(1-r)**2
# state-dependent distances vanish
S=(X+Z)*r
ex=lambda A:sp.simplify((psi.H*A*psi)[0])
assert ex(S)==ex(X)==ex(Z)==0 and c2==1
# values premise: relabel +-sqrt2 and both errors vanish
assert sp.simplify(sp.sqrt(2)*C-X)==sp.zeros(2) and sp.simplify(sp.sqrt(2)*Dp-Z)==sp.zeros(2)
# separate sharp measurements: errors 0, but not one joint measurement with values +-1
assert nrm(x+z)+nrm(x-z)==2*sp.sqrt(2)
print('PASS F03')

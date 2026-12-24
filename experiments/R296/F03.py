import sympy as s
from sympy.physics.quantum import TensorProduct as K
X=s.Matrix([[0,1],[1,0]]); Z=s.diag(1,-1); I=s.eye(2)
w,g1,g2,h1,h2,t=s.symbols('w g1 g2 h1 h2 t',real=True); th,x,z=s.symbols('th x z',real=True)
H=w/2*K(Z,I,I)+K(Z,g1*X,I)+K(Z,I,g2*X)+K(I,h1*X,I)+K(I,I,h2*X)
Q=K(Z,I,I); assert s.simplify(H*Q-Q*H)==s.zeros(8)
# U_1^+ U_0 on one environment spin: opposite signs of g, common h cancels
U=lambda c:(s.cos(c)*I-s.I*s.sin(c)*X)
g,h=s.symbols('g h',real=True); V=(U((-g+h)*t).H*U((g+h)*t)).applyfunc(s.simplify)
sig=(I+x*X)/2
assert s.simplify((sig*V).trace()-(s.cos(2*g*t)-s.I*x*s.sin(2*g*t)))==0
f=s.cos(th)**2+x**2*s.sin(th)**2
assert s.simplify(s.integrate(f,(th,0,2*s.pi))/(2*s.pi)-(1+x**2)/2)==0
R=s.Rational; E=lambda z,x:z+(z+2)*x
assert E(R(1,2),0)==E(0,R(1,4))==R(1,2)
# statement 2, witness: H and Q=Z on the part are independent of 1, and delta exists
N=H.subs({w:2,g1:1,h1:2,g2:0,h2:0}); G=lambda A,B:(A*B).trace()
d=Q-G(Q,N)/G(N,N)*N
assert d.trace()==0 and N.trace()==0 and s.simplify(G(d,N))==0 and G(d,Q)!=0
# statement 3
v=[s.Matrix([1,0,0,0]),s.Matrix([0,0,0,1]),s.Matrix([0,1,1,0])/s.sqrt(2),s.Matrix([0,1,-1,0])/s.sqrt(2)]
P=[a*a.T for a in v]; H4=sum((k*P[k] for k in range(4)),s.zeros(4))
a,b,c,e=s.symbols('a b c e'); QA=K(s.Matrix([[a,b],[c,e]]),I)
assert s.solve(list(QA*H4-H4*QA),[a,b,c],dict=True)==[{a:e,b:0,c:0}]
red=lambda r:s.Matrix(2,2,lambda i,j:r[2*i,2*j]+r[2*i+1,2*j+1])
m=(P[1]+P[3])/2
assert G(m,H4)==G(P[2],H4)==2 and red(P[2])==I/2 and red(m)==s.diag(R(1,4),R(3,4))
print('PASS R296 F03')

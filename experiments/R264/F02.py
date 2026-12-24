import sympy as sp
t,a=sp.symbols('t a',real=True)
X=sp.Matrix([[0,1],[1,0]]);Y=sp.Matrix([[0,-sp.I],[sp.I,0]]);Z=sp.diag(1,-1)
def rs(A,B,v,eta=None):
    eta=eta if eta is not None else sp.eye(v.rows)
    ip=lambda p,q:sp.simplify((p.H*eta*q)[0])
    ea,eb=ip(v,A*v),ip(v,B*v)
    f=A*v-ea*v; g=B*v-eb*v
    return ip(f,f),ip(g,g),ip(f,g)
# generic pure qubit: equality
v=sp.Matrix([sp.cos(a),sp.exp(sp.I*t)*sp.sin(a)])
for (p,q) in [(sp.Rational(1,3),sp.Rational(2,7)),(sp.Rational(5,4),sp.Rational(1,9))]:
    w=v.subs({a:p,t:q}); va,vb,c=rs(X,Z,w)
    assert abs(sp.N(va*vb-c*sp.conjugate(c),50))<sp.Float('1e-40')
w=sp.Matrix([sp.cos(sp.pi/8),sp.sin(sp.pi/8)]); va,vb,c=rs(X,Z,w)
assert sp.simplify(sp.im(c))==0 and sp.simplify(va*vb-c**2)==0 and sp.simplify(c)!=0
# indefinite metric countermodel
eta=sp.diag(1,1,-1); e=sp.Matrix([1,0,0]); f=sp.Matrix([0,1,1]); g=sp.Matrix([0,sp.I,0])
op=lambda h:h*e.T*eta+e*h.H*eta
A,B=op(f),op(g)
for M in (A,B): assert eta*M.H*eta==M
va,vb,c=rs(A,B,e,eta); assert (va,vb,sp.im(c))==(0,1,1)
# entropy bound: series constant and h>=(1-t^2)ln2
n=sp.symbols('n',integer=True,positive=True)
N=40
partial=sum(sp.Rational(1,2*k*(2*k-1)) for k in range(1,N+1))
assert partial==sum(sp.Rational((-1)**(k+1),k) for k in range(1,2*N+1))  # tends to ln 2
h=lambda u:-sum(p*sp.log(p) for p in ((1+u)/2,(1-u)/2) if p!=0)
for u in [sp.Integer(0),sp.Rational(1,7),sp.Rational(1,2),sp.Rational(9,10),sp.Integer(1)]:
    assert sp.N(h(u)-(1-u**2)*sp.log(2),40)>-sp.Float('1e-35')
assert sp.N(2*h(1/sp.sqrt(2))-sp.log(2))>0
# angle: boundary formula on several states (lambda=1)
th=sp.symbols('th',real=True); two=2*sp.pi
def integ(e): return sp.simplify(sp.integrate(sp.expand(e.rewrite(sp.exp)),(th,0,two)))
for coeffs in [{0:1,1:1},{0:1,1:-1},{0:2,1:1,2:sp.I},{3:1}]:
    nrm=sum(abs(c)**2 for c in coeffs.values())*two
    psi=sum(c*sp.exp(sp.I*m*th) for m,c in coeffs.items())/sp.sqrt(nrm)
    pc=sp.conjugate(psi); Lp=-sp.I*sp.diff(psi,th)
    at=integ(th*pc*psi); l=integ(pc*Lp)
    cross=integ((th-at)*pc*(Lp-l*psi))
    lhs=sp.im(cross); rhs=(1-two*sp.simplify((pc*psi).subs(th,0)))/2
    assert sp.simplify(lhs-rhs)==0
    vt=integ((th-at)**2*pc*psi); vl=integ(sp.conjugate(Lp-l*psi)*(Lp-l*psi))
    assert sp.N(vt*vl-rhs**2)>-1e-12
    U=integ(pc*sp.exp(sp.I*th)*psi); absU2=sp.simplify(U*sp.conjugate(U))
    assert sp.N(vl*(1-absU2)-absU2/4)>-1e-12
    if len(coeffs)==1:   # negative control: naive relation is false
        assert vl==0 and sp.simplify(vt-sp.pi**2/3)==0 and vt*vl<sp.Rational(1,4) and U==0
# limits of the indefinite model
w=sp.Matrix([1,sp.Rational(1,2),-sp.Rational(1,2)]); Aw=A*w; ip=lambda p,q:sp.expand((p.H*eta*q)[0])
m=ip(w,Aw); assert ip(w,w)==1 and ip(Aw-m*w,Aw-m*w)==-3 and A**3==sp.zeros(3)
print('PASS F02')

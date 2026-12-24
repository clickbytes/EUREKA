import sympy as sp
t,a,w=sp.symbols('t a w',real=True)
X=sp.Matrix([[0,1],[1,0]]);Z=sp.diag(1,-1)
H=w*Z/2
psi=sp.Matrix([sp.cos(a)*sp.exp(-sp.I*w*t/2),sp.sin(a)*sp.exp(sp.I*w*t/2)])
ex=lambda A:sp.simplify((psi.H*A*psi)[0])
assert sp.simplify(sp.I*psi.diff(t)-H*psi)==sp.zeros(2,1)
vE=ex(H*H)-ex(H)**2; mA=ex(X); vA=1-mA**2; rate=sp.diff(mA,t)
gap=sp.trigsimp(sp.expand((vE*vA-rate**2/4).rewrite(sp.cos)))
target=w**2*sp.sin(2*a)**2*sp.cos(2*a)**2*sp.cos(w*t)**2/4
for s in [{a:sp.Rational(1,3),t:sp.Rational(2,5),w:3},{a:sp.pi/8,t:1,w:2}]:
    assert abs(sp.N((gap-target).subs(s),40))<1e-30   # gap is a square, >=0
# saturation of the orthogonalization bound
p=psi.subs(a,sp.pi/4); ov=(p.subs(t,0).H*p)[0]
assert sp.simplify(ov*sp.conjugate(ov)-sp.cos(w*t/2)**2)==0
# generator-not-energy countermodel
m=sp.cos(2*t); r=sp.diff(m,t).subs(t,sp.pi/4); assert r!=0 and 1-m.subs(t,sp.pi/4)**2==1
# explicit time
A=X+t*sp.eye(2); v=sp.Matrix([1,0]); mean=(v.T*A*v)[0]
assert sp.diff(mean,t)==1 and (v.T*A*A*v)[0]-mean**2==1
# pointer: shifts G*E, disjoint if G|dE|>width, for any duration T
G,E1,E2,width=10,0,1,3; assert G*abs(E2-E1)>width
assert not (1*abs(E2-E1)>width)   # negative control: weak coupling does not separate
# Lorentzian <-> exponential (lambda=1, E0=0)
g,E=sp.symbols('g E',positive=True)
half=sp.integrate(sp.exp(-(g/2-sp.I*E)*t),(t,0,sp.oo),conds='none')
rho=sp.simplify((half+half.subs(sp.I,-sp.I))/(2*sp.pi))
assert sp.simplify(rho-g/(2*sp.pi*(E**2+g**2/4)))==0
# Gaussian line: width x time is not 1
prod=2*sp.sqrt(2*sp.log(2)); assert sp.N(prod)>2.3
# exponential violates the short-time bound
dE,tau=1,1; s0=sp.Rational(1,10)
assert sp.N(sp.exp(-s0/tau)-sp.cos(dE*s0)**2)<0
eta=sp.diag(1,1,-1); e=sp.Matrix([1,0,0]); f=sp.Matrix([0,1,0]); g=sp.Matrix([0,sp.I,sp.I])
op=lambda h:h*e.T*eta+e*h.H*eta
Hm,Am=op(g),op(f)
for M in (Hm,Am): assert eta*M.H*eta==M
ip=lambda p,q:(p.H*eta*q)[0]
assert (Am*e,Hm*e)==(f,g) and ip(g,g)==0 and ip(f,f)==1
d=ip(e,(sp.I*(Hm*Am-Am*Hm))*e); assert abs(d)==2
print('PASS F04')

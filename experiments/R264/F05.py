import sympy as sp
x=sp.symbols('x',real=True); V=sp.symbols('V',positive=True); K=sp.symbols('K',real=True)
# squeezed Gaussian, lambda=1
psi=sp.exp(-(1-2*sp.I*K)*x**2/(4*V)); pc=sp.exp(-(1+2*sp.I*K)*x**2/(4*V))
dp=-sp.I*sp.diff(psi,x)
n=sp.integrate(sp.exp(-x**2/(2*V)),(x,-sp.oo,sp.oo))
mom=lambda f:sp.simplify(sp.integrate(sp.simplify(f/sp.exp(-x**2/(2*V)))*sp.exp(-x**2/(2*V)),(x,-sp.oo,sp.oo))/n)
vx=mom(x**2*pc*psi); cov=sp.simplify(sp.re(mom(pc*x*dp))); vp=mom(sp.diff(pc,x)*sp.diff(psi,x))
assert sp.simplify(vx-V)==0 and sp.simplify(cov-K)==0
assert sp.simplify(vp-(sp.Rational(1,4)+K**2)/V)==0 and sp.simplify(vx*vp-cov**2-sp.Rational(1,4))==0
a,b,c,u,v,w=sp.symbols('a b c u v w')
S=sp.Matrix([[a,b],[c,(1+b*c)/a]]); Sig=sp.Matrix([[u,w],[w,v]])
assert sp.simplify((S*Sig*S.T).det()-Sig.det())==0
# neutron experiment formulas
X=sp.Matrix([[0,1],[1,0]]);Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
f=sp.symbols('f',real=True); O=sp.cos(f)*X+sp.sin(f)*Y; z=sp.Matrix([1,0])
e2=sp.trigsimp((( (O-X)*z).H*((O-X)*z))[0]); assert sp.simplify(e2-(2-2*sp.cos(f)))==0
M=[(sp.eye(2)+k*O)/2 for k in (1,-1)]
h2=sum((((m*Y-Y*m)*z).H*((m*Y-Y*m)*z))[0] for m in M)
assert sp.simplify(sp.trigsimp(h2.rewrite(sp.cos))-2*sp.cos(f)**2)==0
s=sp.symbols('s',real=True); P=2*sp.sqrt(2)*s*(1-2*s**2)
s0=1/sp.sqrt(6); assert sp.diff(P,s).subs(s,s0).simplify()==0
assert sp.simplify(P.subs(s,s0)-4/sp.sqrt(27))==0 and 4/sp.sqrt(27)<1
L=sp.sqrt(2)*(1-2*s**2)+2*s
assert sp.diff(L,s,2)<0 and sp.simplify(L.subs(s,0)-sp.sqrt(2))==0 and sp.simplify(L.subs(s,1/sp.sqrt(2))-sp.sqrt(2))==0
# negative control: unrestricted classical covariance can violate
assert sp.Rational(1,10)*sp.Rational(1,10)<sp.Rational(1,4)
Dbar=sum((m*Y*m for m in M),sp.zeros(2))-Y
assert sp.simplify(Dbar.subs(f,sp.pi/2))==sp.zeros(2) and sp.simplify(Dbar.subs(f,0))!=sp.zeros(2)
# mixture: det of p*S1+(1-p)*S2+means stays >= 1/4
p=sp.Rational(1,3); S1=sp.diag(1,sp.Rational(1,4)); S2=sp.diag(sp.Rational(1,4),1); d=sp.Matrix([1,2])
assert (p*S1+(1-p)*S2+p*(1-p)*d*d.T).det()>=sp.Rational(1,4)
print('PASS F05')

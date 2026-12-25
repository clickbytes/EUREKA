"""R410 first variations, finite aperture, wave and gates."""
import sympy as s
t,x,k,L,T,A,a,W,P=s.symbols('t x k L T A a W P',positive=True)
e,p,q,r,v=s.symbols('e p q r v', real=True)
H=A*s.sqrt((1+e*p)**2-e**2*q**2)
assert (H*s.sqrt(1-e**2*v**2)/A).diff(e).subs(e,0)==p
assert ((1+e*r)*(A/H)**3).diff(e).subs(e,0)==r-3*p
w=W*s.sin(k*x)
R=(a-1)*T*w.diff(x)
assert s.simplify(s.integrate(R,(x,-L/2,L/2))-2*(a-1)*W*T*s.sin(k*L/2))==0
om=k/s.sqrt(3)
psi=P*s.sin(om*t)*s.cos(k*x)/om
assert s.simplify(3*psi.diff(t,2)-psi.diff(x,2))==0
gate=s.integrate(psi.diff(t).subs(x,0),(t,0,T))/T
assert s.simplify(gate.subs(T,s.pi/(2*om))-2*P/s.pi)==0
assert gate.subs(T,2*s.pi/om)==0
print("R410 PASS phase, normalized density, aperture, acoustic and silent gates")

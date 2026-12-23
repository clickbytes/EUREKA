"""R207/F01. Exact local versus averaged classical traces."""
import sympy as s

xi,m,phi,X,lam,V0 = s.symbols('xi m phi X lambda V0',real=True)
V=m**2*phi**2/2+lam*phi**4/4+V0
boxF=2*(X+phi*s.diff(V,phi))
T=-X-4*V+3*xi*boxF
assert s.expand(T.subs(xi,s.Rational(1,6))+m**2*phi**2+4*V0)==0
assert s.expand(T.subs({m:0,lam:0,V0:0})-(6*xi-1)*X)==0
assert s.expand(T.subs({xi:-s.Rational(1,6),m:0,lam:0,V0:0})+2*X)==0
t,x=s.symbols('t x',real=True)
wave=s.cos(t)*s.cos(x)
assert s.diff(wave,x,2)-s.diff(wave,t,2)==0
trace=s.diff(wave,t)**2-s.diff(wave,x)**2
assert trace.subs({t:0,x:s.pi/4})==-s.Rational(1,2)
box=s.diff(wave**2,x,2)-s.diff(wave**2,t,2)
flux=s.integrate(s.diff(wave**2,t),(x,0,2*s.pi))
assert s.integrate(box,(x,0,2*s.pi),(t,0,s.pi/4))==flux.subs(t,0)-flux.subs(t,s.pi/4)==s.pi
assert flux.subs(t,2*s.pi)==flux.subs(t,0)
# Maxwell contraction with arbitrary antisymmetric components.
eta=s.diag(-1,1,1,1)
a,b,c,d,e,f=s.symbols('a b c d e f')
F=s.Matrix([[0,a,b,c],[-a,0,d,e],[-b,-d,0,f],[-c,-e,-f,0]])
F2=(eta*F*eta*F.T).trace()
assert s.expand((eta*(F*eta*F.T-eta*F2/4)).trace())==0
# Traveling cell means and nonuniform zero-mass limit.
M,K,A=s.symbols('M K A',positive=True)
w=s.sqrt(K**2+M**2)
E=A**2*(w**2+K**2+M**2)/4
P=A**2*w*K/2
I=A**2*M*w/2
assert s.expand(E**2-P**2-I**2)==0
ratio=s.cancel(-M**2*A**2/(2*I))
assert s.limit(ratio,M,0,dir='+')==0 and ratio.subs(K,0)==-1
assert s.simplify(ratio.subs(K,M))==-1/s.sqrt(2)
assert (E.subs(A,0),E.subs({K:0,M:0}),I.subs(M,0))==(0,0,0)
print("PASS F01 scalar sign, endpoint flux, Maxwell, periodic invariant and null branches")

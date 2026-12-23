"""E-034. Exact offsets, lapse, DEC/sound, TOV and composition."""
import sympy as s
n,K,g,n0,N,V,L = s.symbols('n K g n0 N V L', positive=True)
C,C0,q1,q2 = s.symbols('C C0 q1 q2',real=True)
P=K*n**g
eps=C*n+P/(g-1)
def zero(y):
    assert s.simplify(y)==0, y
zero(-s.diff(V*eps.subs(n,N/V),V)-P.subs(n,N/V))
zero(eps.subs(C,C0-K*n0**(g-1)/(g-1)).subs(n,n0)/n0-C0)
zero(n**2*s.diff(eps/n,n)-P)
zero(n**2*s.diff(C0+K*s.log(n/n0),n)-K*n)
mu=eps.diff(n)
zero(n*mu.diff(n)-P.diff(n))
inv=(L*q2-q1)/(1-L)
zero(inv+q1-L*(inv+q2))
zero(inv.diff(L)-(q2-q1)/(1-L)**2)
assert inv.subs({q1:2,q2:4,L:s.Rational(5,7)})==3
assert inv.subs({q1:2,q2:4,L:2})==-6
u=K*n**(g-1)
dec=u*(g-2)/(g-1)
causal=g*dec
zero(eps-P-n*(C-dec))
zero(mu-P.diff(n)-(C-causal))
speed=P.diff(n)/mu
zero(g*u*(1/speed-1/(g-1))-C)
for exponent,bound in ((s.Rational(4,3),-2),(s.Rational(5,3),-s.Rational(1,2)),(2,0),(3,s.Rational(3,2))):
    b=max((dec/u).subs(g,exponent).simplify(),(causal/u).subs(g,exponent).simplify())
    assert b==bound
r,m,p,d=s.symbols('r m p d')
A=m+4*s.pi*r**3*p
D=r*(r-2*m)
e=-p-d*D/A
zero(e.subs(d,-(eps+p)*A/D)-eps)
assert e.subs({p:0,m:1,r:5,d:-s.Rational(1,15)})==1
n1,n2,l=s.symbols('n1 n2 l',positive=True)
total=n1+n2
x=n1/total
f=s.Function('f')
F=total*f(x)
zero(n1*F.diff(n1)+n2*F.diff(n2)-F)
zero(F.diff(n1)-F.diff(n2)-s.diff(f(n),n).subs(n,x))
for z in [s.Rational(1,4),s.Rational(3,4)]:
    energy=K*total**2+total*(C+l*(x-z)**2)
    zero(n1*energy.diff(n1)+n2*energy.diff(n2)-energy-K*total**2)
    zero((energy.diff(n1)-energy.diff(n2)).subs({n1:z*n,n2:(1-z)*n}))
print('PASS F02 reference shift, lapse signs, four sharp sound/DEC caps, TOV surface and two composition rays')

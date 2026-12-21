"""Exact algebra in a fixed positive spectator and negative portal regime."""
import sympy as S

t,z = S.symbols('t z',real=True)
h,p,s,r,f = [S.Function(name)(t) for name in ('h','p','s','r','f')]
V = h+2*p*z+s*z**2
F = h-p**2/s
q = -p/s
assert S.expand(V-s*(z-q)**2-F)==0
assert S.factor(S.diff(V,z).subs(z,q))==0
for n in [1,2]:
    formula = S.diff(h,t,n)+2*q*S.diff(p,t,n)+q**2*S.diff(s,t,n)
    if n==2:
        formula -= 2*(p.diff(t)+q*s.diff(t))**2/s
    assert S.factor(F.diff(t,n)-formula)==0
assert S.simplify(F.subs({h:f+s*r**2,p:-s*r})-f)==0
matrix = s*S.Matrix([[r**2,-r],[-r,1]])
assert matrix*S.Matrix([1,r])==S.zeros(2,1) and matrix.trace()==s*r**2+s
assert V.subs({h:1,p:1,s:1,z:0})==1 and F.subs({h:1,p:1,s:1})==0
assert S.diff(-t**2,t,2)!=S.diff(S.Integer(0),t,2)
slopes = []
for spectator,ray in [(1,S.Integer(1)),(2,S.exp(t))]:
    lift = t**2+spectator*ray**2
    assert S.expand(lift-(-spectator*ray)**2/spectator)==t**2
    slopes.append(lift.diff(t).subs(t,0))
assert slopes==[0,4]
local = t**2*(1-t)
assert local.subs(t,0)==local.diff(t).subs(t,0)==0
assert local.diff(t,2).subs(t,0)>0 and local.subs(t,2)<0
assert t.diff(t).subs(t,0)==1
assert (t**4).diff(t,2).subs(t,0)==0
assert all((t**2*(t-1)**2).subs(t,x)==0 for x in [0,1])
print('PASS constrained square, envelope derivatives, family, eigenvalue, sign and global controls')

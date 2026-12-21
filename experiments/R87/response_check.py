import sympy as s
import mpmath as mp
mu,r1,r2,C=s.symbols('mu r1 r2 C',positive=True)
r=s.symbols('r',positive=True)
y=C*s.exp(-mu*r)/r
assert s.simplify(-s.diff(y,r)-(mu+1/r)*y)==0
D=r2-r1
H=s.exp(mu*D)*(1+mu*r1)/(1+mu*r2)
assert s.simplify(s.diff(s.log(H),mu)-D*(1-1/((1+mu*r1)*(1+mu*r2))))==0
assert s.simplify(s.diff(s.log(H),mu,2).subs(mu,0)-(r2*r2-r1*r1))==0
assert s.simplify((r1*y.subs(r,r1))/(r2*y.subs(r,r2))-s.exp(mu*D))==0
b,h=s.symbols('b h',real=True)
assert s.simplify(((b+y)-(b-y))/2-y)==0
assert s.simplify(((b+h+y)-(b-h-y))/2-y-h)==0
K,g,factor=s.symbols('K g factor',nonzero=True)
assert s.simplify((K*g).subs({K:K/factor,g:g*factor},simultaneous=True)-K*g)==0
# Exact 50-digit numerical check of the range and noise bound.
mp.mp.dps=50
rv=[mp.mpf(2),mp.mpf(3)]; muv=mp.mpf('0.5'); cv=mp.mpf('0.3')
ds=[cv*mp.exp(-muv*ri)/ri for ri in rv]
recovered=mp.log(rv[0]*ds[0]/(rv[1]*ds[1]))/(rv[1]-rv[0])
assert abs(recovered-muv)<mp.mpf('1e-45')
eps=mp.mpf('1e-8')
bound=sum(-mp.log(1-eps/abs(d)) for d in ds)/(rv[1]-rv[0])
for e1 in [-eps,eps]:
 for e2 in [-eps,eps]:
  noisy=mp.log(rv[0]*(ds[0]+e1)/(rv[1]*(ds[1]+e2)))/(rv[1]-rv[0])
  assert abs(noisy-muv)<=bound
print('PASS clock/force inverses and nuisance controls; abs range residual',mp.nstr(abs(recovered-muv),8),'bounded error',mp.nstr(bound,12))

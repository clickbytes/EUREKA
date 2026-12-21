import sympy as s
from fractions import Fraction as Q
nodes=[Q(1,3),Q(2,3),Q(1)]; c=[5,-4,1]; delta=Q(1,60)
records=[]
for sign in [1,-1]:
 dist=[]
 for x,k in zip(nodes,c):
  dist.extend([(x,Q(1,6)+sign*delta*k),(-x,Q(1,6)-sign*delta*k)])
 assert all(w>0 for _,w in dist) and sum(w for _,w in dist)==1
 records.append(dist)
mom=lambda d,j:sum(w*x**j for x,w in d)
h=lambda d:sum(w*x*abs(x) for x,w in d)
for j in [0,1,2,3,4,6,8]: assert mom(records[0],j)==mom(records[1],j)
assert mom(records[0],2)==Q(14,27) and h(records[0])==-Q(1,135) and h(records[1])==Q(1,135)
x=s.symbols('x',real=True); residual=x*x-x/3-2*x**3/3
roots=[(1-1/s.sqrt(3))/2,(1+1/s.sqrt(3))/2]
assert all(s.simplify(s.diff(residual,x).subs(x,r))==0 for r in roots)
assert all(s.simplify(residual.subs(x,r)**2-s.Rational(1,972))==0 for r in roots)
assert s.simplify(residual.subs(x,0))==0 and residual.subs(x,1)==0
assert s.sqrt(3)/54<3-2*s.sqrt(2)
for d in records:
 pp=sum(w*x*x for x,w in d if x>0); pm=sum(w*x*x for x,w in d if x<0)
 assert pp-pm==h(d) and pp+pm==mom(d,2)
print('PASS m0,m1,m2,m3 collision with h ±1/135; exact cubic error bound sqrt(3)/54; hemisphere identity')

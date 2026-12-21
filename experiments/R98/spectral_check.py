import sympy as s
b,u,c,h,nu,E=s.symbols('beta mu c h nu E',real=True, positive=True)
G=1/s.sqrt(1-b*b); D=G*(1-b*u); up=(u-b)/(1-b*u)
# In domain beta,mu in [-1,1], 1-beta mu>0; verify algebra by factor cancellation.
assert s.simplify(D**2*up*(u-b)/(1-b*u)-G**2*(u-b)**2)==0
assert s.simplify(D**2*(u-b)/(1-b*u)/D-G*(u-b))==0
assert s.simplify((D**2*up**2).subs(u,1)-G**2*(1-b)**2)==0
assert s.simplify((D**2*up**2).subs(u,-1)-G**2*(1+b)**2)==0
from fractions import Fraction as Q
A=[(1,2,Q(1,2)),(-1,1,Q(1,2))];B=[(1,1,Q(1,2)),(-1,2,Q(1,2))]
assert sum(w/f for _,f,w in A)==sum(w/f for _,f,w in B)==Q(3,4)
for j in range(5):assert sum(w*x**j for x,_,w in A)==sum(w*x**j for x,_,w in B)
for f0 in [1,2]:assert sum(w for _,f,w in A if f==f0)==sum(w for _,f,w in B if f==f0)
response=lambda d:sum(w*x*abs(x) for x,f,w in d if f>Q(3,2))
assert response(A)==Q(1,2) and response(B)==-Q(1,2)
print('PASS boosted spectral energy/count/force kernel and same-marginal selective force collision')

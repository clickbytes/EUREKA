"""R586. Signed crossing of finite exponential matter fractions."""
from fractions import Fraction as Q
import sympy as sp

p,q,z,x,y,r = sp.symbols("p q z x y r",positive=True)
G = (sp.log(1+p*(sp.exp(z)-1))-sp.log(1+q*(sp.exp(z)-1)))/(p-q)
def share(c):
    return c*sp.exp(z)/(1+c*(sp.exp(z)-1))
eta = share(p)+share(q)
K = sum(share(c)*(1-share(c)) for c in (p,q))
assert sp.cancel(G.diff(z)-sp.exp(z)/((1+p*(sp.exp(z)-1))*(1+q*(sp.exp(z)-1))))==0
assert sp.cancel(G.diff(z,2)/G.diff(z)-1+eta)==0
assert sp.cancel(eta.diff(z)-K)==0
print("PASS CE1 normalized exact scale derivative and composition flow")
P = 1+2*z*(1-eta)-2*y/x-y**2
rate = P.diff(x) + (1+2*y/x+y**2)*P.diff(y)+2*z/y*P.diff(z)
reduced = -2/y+2/x*(1-y/x-3*y*y-x*y**3)-4*z*z*K/y
assert sp.simplify(sp.together(rate-reduced-2*P/y))==0
assert 3*Q(3,4)**2 > 1
assert sp.expand(1+r/x-3*r**2+x*r**3-
                 (1+r/x-4/x**2+(r-2/x)**2*(x*r+1)))==0
assert 1-4*Q(1,16)>0
print("PASS CE2–CE3 exact root remainder and inverse-phase cubic")
eps = Q(9,80000)
J = 1/(1-eps)
cost=Q(2,50)+J*(3*eps+Q(9,2)*eps+Q(3,4)*eps**2)
cost += eps*J**2+Q(3,2)*eps*J**2*(2+eps)+4*eps**2*J**3
assert cost < Q(1,20)
assert (Q(1,20)-Q(1,200))*(1-Q(2,1000))-Q(1001,1000)*(Q(2)*Q(13,50)*Q(41,20))**2*Q(1003,1000)/1000>Q(1,25)
print("PASS CE4–CE5 finite pair tangent and log-driver contrast reserve",cost)

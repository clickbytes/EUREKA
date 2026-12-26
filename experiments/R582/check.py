"""CA1–CA5. Single-material-ratio curvature with a signed readout."""
import sympy as sp
from fractions import Fraction as Q

A,B,z,x,y,r = sp.symbols("A B z x y r",positive=True)
F = (sp.log(1+A*z)-sp.log(1+B*z))/(A-B)
G = 1/((1+A*z)*(1+B*z))
assert sp.cancel(F.diff(z)-G)==0
h = [C*z/(1+C*z) for C in (A,B)]
eta = sum(h)
K = sum(v*(1-v) for v in h)
assert sp.cancel(z*G.diff(z)+G*eta)==0
assert sp.cancel(z*eta.diff(z)-K)==0
print("PASS CA1 finite two-mass gradient and evolving fractions")
def dot(expr):
    return expr.diff(x)+2*z/y*expr.diff(z)+(1+2*y/x+y*y)*expr.diff(y)
D = 1-2*eta-2*y/x-y*y
assert sp.cancel(dot(dot(F))-2*G*z/y**2*D)==0
rate = -4*K/y-2*(y+1/x)*(1+2*y/x+y*y)+2*y/x**2
assert sp.cancel(dot(D)-rate)==0
print("PASS CA2 direct second derivative and curvature bracket")
assert sp.cancel(rate.subs(y,-r)-(4*K/r+2*(r-1/x)*(1-2*r/x+r*r)-2*r/x**2))==0
assert sp.cancel(K-eta*(1-eta)-2*h[0]*h[1])==0
assert sp.expand(2*r/x-r*r-(1/x**2-(r-1/x)**2))==0
assert 1-3*Q(1,16)>0
assert Q(17,32)*Q(15,32)==Q(255,1024)
assert 8*Q(255,1024)-Q(1,2)-Q(1,16)>0
print("PASS CA3 both inverse-velocity branches, small negative interval")
u,v = sp.symbols("u v",real=True)
assert sp.cancel((v*v-u*(-2*v/x-u))-(u*u+v*v+2*u*v/x))==0
assert sp.cancel(G.subs(B,0)-1/(1+A*z))==0
assert sp.cancel(((1+A*z)/(1+B*z)).subs(B,A)) == 1
print("PASS CA4–CA5 phase derivative, one dark share and equal-share cancellation")

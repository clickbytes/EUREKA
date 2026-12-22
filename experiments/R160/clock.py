"""Exact symbolic controls for R160 arm C (no sampled or fitted values)."""
import sympy as sp

x, c, v, b = sp.symbols("x c v b", real=True)
J = sp.Function("J")
gamma = 1 / sp.sqrt(1 - v**2 / c**2)
r = 1 / gamma
beta2 = v**2 / c**2
Bprime = b
Mprime = 1 - b

# R159 L=-B-M/gamma+J beta^2/2; fixed-p internal response is -L_x.
local_rate = sp.simplify(Bprime + Mprime*r - sp.diff(J(x), x)*beta2/2)
assert sp.simplify(local_rate - (b + (1-b)*r - sp.diff(J(x), x)*beta2/2)) == 0
assert sp.simplify(local_rate.subs(v, 0) - 1) == 0
assert sp.simplify(local_rate.subs(sp.diff(J(x), x), 0) - (b+(1-b)*r)) == 0
assert sp.simplify(local_rate.subs(b, 0).subs(sp.diff(J(x), x), 0) - r) == 0
assert sp.simplify(local_rate.subs(b, 1) - (1-sp.diff(J(x), x)*beta2/2)) == 0

B,M=sp.Function("B"),sp.Function("M")
p=sp.symbols("p")
L=-B(x)-M(x)*r+J(x)*beta2/2
assert sp.simplify(-L.diff(x).subs({B(x).diff(x):b,M(x).diff(x):1-b})-local_rate)==0
assert sp.simplify(local_rate.subs(J(x).diff(x),b)-r-b*(1-r)**2/2)==0
dv=sp.symbols("dv")
V=sp.Function("V")(x)
assert sp.simplify((p*V-L.subs(v,V)).diff(x).subs(p,L.diff(v).subs(v,V))+L.diff(x).subs(v,V))==0
assert sp.simplify(L.diff(v,2)*c**2-M(x)/r**3-J(x))==0
x1,x2,T,h,Q=sp.symbols("x1 x2 T h Q",positive=True)
bump=((x-x1)*(x-x2))**2
assert all(bump.diff(x,k).subs(x,z)==0 for k in (0,1) for z in (x1,x2))
n=sp.symbols('n',integer=True)
assert sp.simplify(sp.exp(sp.I*T*Q*(2*sp.pi*n*h/(Q*T))/h))==1
u,w=sp.symbols('u w')
H1,H2=sp.Function('H1'),sp.Function('H2')
Y=H2(w)-H1(u)-v*(w-u)
assert sp.expand(H2(u)-H1(u)-Y-(H2(u)-H2(w)-v*(u-w)))==0
assert sp.expand(Y-H2(w)+H1(w)-(H1(w)-H1(u)-v*(w-u)))==0
print("PASS compensated derivative, Hessian, double zeros, phase winding and two convex gaps")

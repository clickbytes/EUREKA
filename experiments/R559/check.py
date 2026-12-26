"""One fixed phase over an interval, using exact endpoints and period increments."""
import sympy as sp

x = sp.symbols("x", real=True)
p = sp.symbols("p", positive=True)
h = sp.symbols("h", positive=True)
r = sp.symbols("r", positive=True)
Z=sp.integrate(r**2,(r,1-h,1+h))
assert sp.simplify(Z-2*h*(1+h**2/3))==0
assert sp.integrate(r**2/Z,(r,1-h,1+h)).simplify()==1
print("PASS BD1 positive exposure normalization and absorption of r^-2")

z=sp.sin(x)**2
f=z**2*(z-sp.Rational(1,2))
F=x/8-sp.Rational(7,64)*sp.sin(2*x)+sp.sin(4*x)/32-sp.sin(6*x)/192
res=sp.trigsimp(sp.expand_trig(F.diff(x)-f),method="fu")
assert res==0, res
print("PASS BD2 primitive of the signed regular-mode contrast")
assert sp.trigsimp(F.subs(x,x+sp.pi)-F-sp.pi/8)==0
low=-sp.pi/4
high=sp.pi/3
margin=sp.simplify(F.subs(x,high)-F.subs(x,low))
assert sp.simplify(margin-(7*sp.pi/96-5*sp.Rational(1,48)-9*sp.sqrt(3)/128))==0
lower=7*sp.Rational(157,50)/96-5*sp.Rational(1,48)-9*sp.Rational(26,15)/128
assert sp.Rational(26,15)**2>3 and lower>sp.Rational(1,400)
assert sp.simplify(F.subs(x,sp.pi-x)+F-sp.pi/8)==0
print("PASS BD3 reflection, signed period, and full negative lobe plus shoulder",margin)
assert sp.simplify(z.subs(x,high))==sp.Rational(3,4)
assert sp.simplify(f.subs(x,sp.pi/4))==0
assert sp.simplify(f.subs(x,high))==sp.Rational(9,64)
print("PASS BD4 zero branch and end signs")
# Disconnected paired times within |r-1|<=h at p=n*pi+pi/4.
n=sp.symbols('n',integer=True,positive=True)
pn=n*sp.pi+sp.pi/4
rn=[1-sp.pi/(4*pn),1+sp.pi/(4*pn)]
assert sp.simplify(sp.pi/(4*pn)-1/(4*n+1))==0
assert [sp.trigsimp(sp.sin(sp.cancel(pn*u))**2) for u in rn]==[0,1]
# Use a visible low node as well.
s0=sp.asin(sp.Rational(1,4))
rlo=(n*sp.pi+s0)/pn
rhi=(n*sp.pi+sp.pi/2)/pn
assert sp.trigsimp(sp.sin(sp.cancel(pn*rlo))**2)==sp.Rational(1,16)
assert sp.trigsimp(sp.sin(sp.cancel(pn*rhi))**2)==1
d=[(2*sp.Rational(1,16)**i+1)/3 for i in range(3)]
assert d[1]==sp.Rational(3,8) and d[2]/d[1]==sp.Rational(43,48)
assert d[1]<d[0]/2 and d[2]>3*d[1]/4
print("PASS BD5 same-frequency two-lobe gate at unbounded phase violates connected-law implication")

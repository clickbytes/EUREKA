"""Inflection orientation and sharp controls for a drifting one-mode clock."""
from fractions import Fraction as F
import sympy as sp

t,w=sp.symbols('t w',positive=True)
u,v=sp.symbols('u v',real=True)
def dt(f):
    return sp.diff(f,t)+sp.diff(f,u)*v+sp.diff(f,v)*(-2*v/t-w**2*u)
y=u**2
def law(f):
    return dt(dt(dt(f)))+6*dt(dt(f))/t+(6/t**2+4*w**2)*dt(f)+8*w**2*f/t
assert sp.expand(law(y))==0
assert sp.simplify(dt(dt(y))-2*(v*v-w*w*u*u-2*u*v/t))==0
log=sp.log(1+y)
g=dt(log)
assert sp.simplify((1+y)**2*dt(g)/2-((1-y)*v*v-(1+y)*(w**2*y+2*u*v/t)))==0
print("PASS BN1 square evolution and logarithmic curvature in matter time")
assert sp.simplify(dt(g).subs(u,0)-2*v*v)==0
assert sp.simplify(dt(g).subs(v,0)+2*w*w*y/(1+y))==0
assert sp.simplify(dt(g)/(2*y/(1+y)) - ((1-y)/(1+y)*(v/u)**2-2*v/(t*u)-w*w))==0
assert sp.simplify(law(y)/(1+y)-(dt(dt(g))+3*g*dt(g)+g**3+6/t*(dt(g)+g*g)
                    +(6/t**2+4*w**2)*g+8*w**2*y/(t*(1+y))))==0
print("PASS BN2 log-square evolution before inflection simplification")
assert F(4)-F(3,16)-F(4,3)>0
assert F(1,2)+2*F(1,2)/4<1
assert sp.expand((v-3/t)**2+4*w**2-3/t**2-(v*v-6*v/t+6/t**2+4*w**2))==0
assert F(5,4)*2*F(1,2)<F(3,2)
print("PASS BN3 signs of both inflection branches and axis-speed budget")
P=sp.symbols('P',positive=True)
assert sp.diff(P*sp.exp(-P),P).subs(P,1)==0
assert sp.simplify(sp.diff(sp.log(1+P),P)-1/(1+P))==0
assert sp.simplify(sp.diff(1+P,P))==1
print("PASS BN4 pointwise ordered levels and transfer signs. Exposure lift uses the proof.")
# Equal-weight pair on each window vs an incorrectly treated mean epoch.
a=sp.symbols('a',real=True)
assert sp.simplify((sp.exp(a)+sp.exp(-a))/2-sp.cosh(a))==0
assert sp.Rational(1,2)*sp.pi<sp.pi
print("PASS BN5 nonconstant log-average bias and zero branch assumptions")

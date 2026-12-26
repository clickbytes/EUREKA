"""Regular one-field slope and second-derivative comparison with an explicit positive mode."""
from fractions import Fraction as F
import sympy as sp

t,tc,w,lo=sp.symbols('t t_c omega omega_min',positive=True)
x=w*tc
f=(tc/t)**2*sp.sin(w*t)**2/(2*w**2)
slope=lo/w*(sp.sin(2*x)-2*sp.sin(x)**2/x)
accel=sp.cos(2*x)-sp.sin(x)**2/x**2
assert sp.trigsimp(2*lo*f.diff(t).subs(t,tc)-slope)==0
assert sp.trigsimp((f.diff(t,2)+4*f.diff(t)/t).subs(t,tc)-accel)==0
print("PASS BK1 calibrated derivative pair with matter envelope")
m=sp.symbols('m',integer=True,positive=True)
assert slope.subs(w,m*sp.pi/tc)==0 and accel.subs(w,m*sp.pi/tc)==1
pmin=3000
base=F(2,pmin)+F(1,pmin**2)
slack=2*F(22,7)/pmin+base
assert slack<F(1,300)
assert (1+base)/(1-slack)<F(1004,1000)
print("PASS BK2 nodes, circle comparison and 1.004 strength ceiling")
r=sp.symbols('r',positive=True)
expanded=(tc/t)**2*(-2*w*sp.sin(2*w*t)-6*sp.cos(2*w*t)/t+
             9*sp.sin(2*w*t)/(w*t**2)-12*sp.sin(w*t)**2/(w**2*t**3))
assert sp.trigsimp(sp.diff(f,t,3)-expanded)==0
assert sp.integrate(r**2,(r,0,1))/2==F(1,6)
print("PASS BK3 exact third derivative and integral remainder factor")
H=F('67.4')/F('977.8e9')
epoch=2/(3*H)
N=6*H*H*F('.315')*F('.0085')
a,b=[mass*31557600/F('6.582119569e-16') for mass in (F('7.4e-30'),F('5.08e-29'))]
assert a*epoch>=3000 and (b-a)*epoch>=F(44,7)
for L,cap in [(5,F('1.56e-26')),(20,F('1.00e-24'))]:
    tmin=epoch-L
    M=(epoch/tmin)**2*(2*b+6/tmin+9/(a*tmin**2)+12/(a**2*tmin**3))
    err=F(501,250)*N*M*L**3/6
    assert 0<err<cap
    print("PASS BK4 total span [yr], conditional error cap",2*L,float(err), "half",float(err/2))
# Branch obstructions. At a node f=0, f'=0, f''=1. A crest has negative slope.
at_crest={w:(m+sp.Rational(1,2))*sp.pi/tc}
assert sp.simplify(slope.subs(at_crest))<0
assert sp.simplify(f.diff(t).subs(t,tc).subs(w,m*sp.pi/tc))==0
print("PASS BK5 fixed mass derivative obstruction and dark branch")

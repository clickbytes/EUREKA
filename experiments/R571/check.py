"""BP1–BP5. Third-order local agreement and fourth-derivative distance."""
from fractions import Fraction as F
import sympy as s
w,t,tc,W=s.symbols('w t tc W', positive=True)
n=s.symbols("n",integer=True,positive=True)
f=(tc/t)**2*s.sin(w*t)**2/(2*w**2)
u=w*tc
def jet(g,k):
    return s.trigsimp(s.diff(g,t,k).subs(t,tc))

j2=s.cos(2*u)-2*s.sin(2*u)/u+3*s.sin(u)**2/u**2
j3=-w/W*s.sin(2*u)-3/(W*tc)*s.cos(2*u)+s.Rational(9,2)*s.sin(2*u)/(W*w*tc**2)-6*s.sin(u)**2/(W*w**2*tc**3)
assert s.simplify(jet(f,2)-j2)==0
assert s.simplify(jet(f,3)/(2*W)-j3)==0
print("PASS BP1 raw curvature and normalized third derivative")
for k in (n-1,n):
    assert j2.subs(w,k*s.pi/tc)==1
    assert j3.subs(w,k*s.pi/tc)==-3/(W*tc)
z=F(1,3000)
a=2*z+3*z*z
b=3*z+F(9,2)*z*z+6*z**3
delta=a+b+2*F(22,7)*z
assert delta<F(1,250)
assert (1+a+b)/(1-delta)<F(1006,1000)
print("PASS BP2–BP3 common direction at bounding nodes and gain <=1.006 N")
M4=(tc/t)**2*(-4*w**2*s.cos(2*w*t)+16*w*s.sin(2*w*t)/t+36*s.cos(2*w*t)/t**2
    -48*s.sin(2*w*t)/(w*t**3)+60*s.sin(w*t)**2/(w*w*t**4))
assert s.trigsimp(f.diff(t,4)-M4)==0
r=s.symbols('r',real=True)
assert s.integrate(r**3,(r,0,1))/6==s.Rational(1,24)
print("PASS BP4 fourth derivative, L^4/24 integral remainder")
H=F("67.4")/F("977.8e9")
age=2/(3*H)
N=6*H*H*F(".315")*F(".0085")
low,high=[m*31557600/F("6.582119569e-16") for m in (F("7.4e-30"),F("5.08e-29"))]
assert low*age>3000 and (high-low)*age>F(44,7)
for width,cap in ((5,F("9.48e-32")),(20,F("2.44e-29"))):
    lo=age-width
    sup=(age/lo)**2*(4*high**2+16*high/lo+36/lo**2+48/(low*lo**3)+60/(low**2*lo**4))
    error=F(1003,500)*N*width**4*sup/24
    print("BP5 total span yr / upper witness / overlap allowance",width*2,float(error),float(error/2))
    assert 0<error<cap
assert s.simplify(jet(f,3).subs(w,n*s.pi/tc)+6/tc)==0
assert s.simplify(jet(f,2).subs(w,(n+s.Rational(1,2))*s.pi/tc)+1-3/((n+s.Rational(1,2))*s.pi)**2)==0
print("PASS BP5 matter-era endpoint obstruction at fixed mass")

"""Small-signal four-reading fit, and a hard budget counterexample."""
from fractions import Fraction as F
import sympy as sp


tilt=F(1,20)
assert F(21,20)/(1-tilt) < F(9,8)
assert F(21,20)*8 < 9*F(47,50)
print("PASS BU1-BU2 sufficient 9/8 budget slack in a common calibrated band")
# Illustrative two-mode witness of R570.
H=F('67.4')/F('977.8e9')
N=6*H**2*F('.315')*F('.0085')
tc=2/(3*H)
lo=F('7.4e-30')*31557600/F('6.582119569e-16')
hi=F('5.08e-29')*31557600/F('6.582119569e-16')
assert lo*tc>3000 and (hi-lo)*tc>F(44,7)
assert 2*hi*F(41,40)*20<F(1,100)
assert N/lo**2 < F(1,1000)
assert 41*hi+41/(tc-21) < 1
assert F(9,8)*N/hi**2 < F(1,1000)
print("PASS BU3 envelope at 40 years including the two outer half widths")
# BU4 center competition with 90 percent of the square at the high endpoint.
assert 1200*F(314159,100000)+3*F(314159,100000)/4>3700
assert 1200*F(22,7)+3*F(22,7)/4<3800
l=F(1,100000)
alpha=l/3000
q2=1/(1-alpha)**2
wmax=F(1,2999)
rate=2+6*wmax+12*wmax**2+15*wmax**3+18*wmax**4
assert rate < 3
R=F(3,2)*(q2-1)+l*rate
assert R<F(21,10**6)
floorq=1-2*F(22,7)/3700
assert q2/(2*F(3,4)**2)<1
assert q2*(F(1,2)+wmax)*F(4,3)<1
assert q2*(1+2*wmax+3*wmax**2)<2
assert 2*q2*(1+3*wmax+F(9,2)*wmax**2+6*wmax**3)<3
assert 1+F(1,1000000)>1+F(15,2)*F(1,10**7)+F(1,10**14)
assert R+F(1,1000000)<F(22,10**6)
print("PASS BU4 derivative box and exact nonlinear deviation <22 ppm")
Q=F(22,10**6)
# Low-frequency competitor subinterval.
assert 1+(-F(3,2)+3)/3700+F(9,2)*wmax**2+6*wmax**3+Q>F(99978,100000)
pmin=3000
assert F(1,1)-F(3,2)/3800+F(3,20)/3700+F(9,2)*wmax**2+6*wmax**3+Q < F(99978,100000)
assert 1-F(3,1)/3700-F(9,2)*wmax**2-6*wmax**3-Q>F(9989,10000)
assert F(9989,10000)**2+F(1,20)**2>1
# Terminal mass branch.
assert 2*F(1,pmin)+3*F(1,pmin**2)+Q < F(1,1000)
a=F(1,32)
sinlo=a-a**3/6
coslo=1-a*a/2
assert sinlo/10-Q>F(3,1000)
hilo=F(1)-F(22,7)/3700
ylow=hilo*coslo-3*a/3700-F(9,2)*wmax**2
yhi=F(1)-F(9,2)*wmax**2
assert (9*yhi+ylow)/10-Q>F(9998,10000)
print("PASS BU4 disjoint high band wedge and bounded positive pair")
# Sign of both moment coordinates and support functions on a common scale.
v=sp.symbols('v',real=True)
P=sp.pi
U=1200*P+3*P/4
U2=U-P+sp.Rational(1,64)
for expr in [sp.cos(2*U),sp.sin(2*U)+1,
             sp.cos(2*U2)-sp.sin(sp.Rational(1,32)),sp.sin(2*U2)+sp.cos(sp.Rational(1,32))]:
    assert sp.simplify(sp.expand_trig(expr))==0
print("PASS BU5 exact terminal phases, common scale and switch geometry")

"""A strictly positive early pair that alternates about an affine line on five windows."""
from fractions import Fraction as F
import sympy as s
import mpmath as mp
x,r,beta,d,t,w=s.symbols('x r beta d t omega',real=True)
n=s.symbols('n',integer=True,positive=True)
assert s.sin(n*s.pi+x/2)**2 == s.sin(x/2)**2
assert s.simplify(2*s.sin((2*n+s.Rational(1,2))*s.pi+r*x/2)**2-1-s.cos(r*x))==0
for m in (1,r):
    u=s.sin(w*m*t)/t
    assert s.simplify(u.diff(t,2)+2*u.diff(t)/t+(w*m)**2*u)==0
print("PASS BO1 two regular phases and the static proper origin")

b=(s.Rational(1,2)-d*d/6)/(r*r/2-6*beta*beta-r**4*d*d/6)
c=(b*r**4-1)/24
assert s.cancel(s.Rational(1,2)-b*r*r/2+6*b*beta**2+4*c*d**2)==0
D=(1+beta*x)**2
P=1-s.cos(x)+b*(1+s.cos(r*x))
line=2*b-4*b*beta*x-2*c*d**4
idn=P-line*D-c*(x**4-4*d**2*x**2+2*d**4)-4*b*beta**3*x**3-2*c*d**4*(2*beta*x+beta**2*x**2)
assert all(s.cancel(s.diff(idn,x,k).subs(x,0))==0 for k in range(6))
print("PASS BO2 lifted affine zero, fourth-degree cancellation and residual")
B=F(1,1000)
Dmax=F(1,100)
R=F(201,100)
u=F(41,20)
blo,bhi=F(6,25),F(13,50)
assert blo<(F(1,2)-Dmax**2/6)/(R**2/2)
assert (F(1,2))/(2-6*B**2-R**4*Dmax**2/6)<bhi
clo,chi=F(11,100),F(7,50)
assert (blo*16-1)/24>clo and (bhi*R**4-1)/24<chi
assert (u-F(1,10))**4-4*(u-F(1,10))**2+2>F(6,5)
assert 2-4*F(1,400)>F(6,5)
assert (3*F(1,20)+F(1,400))**2<2-F(6,5)
odd=4*bhi*u**3/512
den=2*chi*(2*B*u*Dmax+(B*u*Dmax)**2)
sixth=(1+bhi*R**6)*u**6*Dmax**2/720
raw=(clo*F(6,5)-odd-den-sixth)/(1+B*u*Dmax)**2/2
assert raw>F(1,20)
assert (1+bhi)/(1-B*u*Dmax)**2<2
assert (bhi*(1+2*B*u*Dmax)+chi*Dmax**4)<1
assert blo*(1-2*B*u*Dmax)>chi*Dmax**4
assert 2*R*u*Dmax+2*B*u*Dmax/(1-B*u*Dmax)<1
print("PASS BO3 whole-window arithmetic margin > A d^4/20 and phase ceiling")
loss=(2*bhi*u)**2/2/500
assert F(1,20)/(1+F(2,1000))-loss>F(1,25)
assert 2*F(1,100)+F(1,100)<F(1,25)
assert (R**2/2+6*B**2)*u**2/(2*(1-B*u*Dmax)**2)<5
assert F(5,1000)<F(1,100)
print("PASS BO4 fractional convention, exposure mismatch in two boxes, coefficient radius")
mp.mp.dps=55
H0=mp.mpf('67.4')/mp.mpf('977.8e9')
tc=2/(3*H0)
N=6*H0**2*mp.mpf('.315')*mp.mpf('.0085')
R0=mp.mpf(4801)/2400
om=1200*mp.pi/tc
beta0=1/(2*om*tc)
for L in (5,20):
    dd=om*L
    B0=(mp.mpf('.5')-dd**2/6)/(R0**2/2-6*beta0**2-R0**4*dd**2/6)
    A=N/(2*om**2*(1+B0*R0**2))
    assert 0<512*beta0**3<=dd<=mp.mpf('.01')
    assert A*beta0**2<dd**2/500 and A<=mp.mpf('.001')
    print("BO5 span (yr), d, b, conditional A, per-reading error, ratio displacement",
          2*L,*(mp.nstr(v,14) for v in (dd,B0,A,A*dd**4/100,dd**2/1000)))
print("PASS BO5 dimensionless levels, 10 and 40 proper years, fixed calibration")

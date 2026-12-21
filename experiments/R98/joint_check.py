import sympy as s
from fractions import Fraction as Q
# Checkerboard exact null and response span.
D=s.Matrix([[1,-1],[-1,1]]); ones=s.ones(2,1)
assert D*ones==s.zeros(2,1) and D.T*ones==s.zeros(2,1)
t=s.symbols('t',real=True); W=s.Matrix([[t,s.Rational(1,2)-t],[s.Rational(1,2)-t,t]])
assert W*ones==ones/2 and W.T*ones==ones/2
assert W[0,0]-W[1,0]==2*t-s.Rational(1,2)
eta,x,eps=s.symbols('eta x eps',real=True)
phi=lambda x:(1-x*x)**2
dplus=eps*phi(eta);dminus=eps*s.exp(-4*eta)*phi(eta)
assert s.simplify(s.exp(-2*eta)*dplus-s.exp(2*eta)*dminus)==0
assert s.Rational(1,10000)*8*s.exp(4)<s.Rational(1,4)
assert phi(1)==phi(-1)==0 and s.diff(phi(x),x).subs(x,1)==s.diff(phi(x),x).subs(x,-1)==0
# Monochromatic threshold: the two separate Doppler-corrected tails switch at opposite rapidities.
import mpmath as mp
mp.mp.dps=50
for v in [mp.mpf('-.5'),mp.mpf('0'),mp.mpf('.5')]:
 dp=mp.exp(-mp.atanh(v));dn=1/dp
 assert abs(dp-mp.sqrt((1-v)/(1+v)))<mp.mpf('1e-45')
 print('beta',mp.nstr(v),'positive Doppler',mp.nstr(dp,15),'negative Doppler',mp.nstr(dn,15))
print('PASS joint marginal null, cross-difference response and combined Doppler-scan null')

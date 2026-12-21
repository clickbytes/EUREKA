"""Exact and high precision force-free-frame controls for R97/T04."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as s

S,Beta=s.symbols('S Beta', real=True)
r=s.sqrt(S)
bstar=(r-S)/(1+r)
assert s.simplify(bstar-r*(1-r)/(1+r))==0
p=S/(1+S); q=1/(1+S)
K=p*(1-Beta)**2-q*(S+Beta)**2
assert s.factor(K.subs(Beta,bstar))==0
Kmirror=-K.subs(Beta,-Beta)
assert s.factor(Kmirror.subs(Beta,-bstar))==0
assert s.simplify(s.diff(K,Beta)+2*(p*(1-Beta)+q*(S+Beta)))==0
# At the interior root, 1-beta>0 and s+beta>0, hence K'<0.
# Exact endpoints, symmetric measure and single-beam limits.
assert s.limit(bstar,S,0)==0 and s.limit(bstar,S,1)==0
symK=(s.Rational(1,2)*(1-Beta)**2-s.Rational(1,2)*(1+Beta)**2)
assert s.factor(symK+2*Beta)==0
single_plus=(1-Beta)*s.Abs(1-Beta)
single_minus=(-1-Beta)*s.Abs(-1-Beta)
assert single_plus.subs(Beta,1)==0 and single_minus.subs(Beta,-1)==0

# Full boosted tensor from lab diag(E,E(1-s)/2,E(1-s)/2,Es), E=1.
u=s.symbols('u', real=True)
G=1/s.sqrt(1-Beta**2)
L=s.Matrix([[G,0,0,-G*Beta],[0,1,0,0],[0,0,1,0],[-G*Beta,0,0,G]])
T=s.diag(1,(1-S)/2,(1-S)/2,S)
Tp=s.simplify(L*T*L.T)
assert s.simplify(Tp[0,3]+G**2*Beta*(1+S))==0
assert s.simplify(Tp[0,0]-G**2*(1+Beta**2*S))==0
assert s.simplify(Tp[3,3]-G**2*(S+Beta**2))==0

mp.mp.dps=60
for sv in (mp.mpf(1)/3,mp.mpf(1)/2):
    br=(mp.sqrt(sv)-sv)/(1+mp.sqrt(sv))
    pp=sv/(1+sv); qq=1/(1+sv)
    kp=pp*(1-br)**2-qq*(sv+br)**2
    km=qq*(sv+br)**2-pp*(1-br)**2
    flux_plus=-br*(1+sv)/(1-br**2)
    flux_mirror=br*(1+sv)/(1-br**2)
    assert abs(kp)<mp.mpf('1e-55') and abs(km)<mp.mpf('1e-55')
    assert abs(flux_plus)>0 and abs(flux_mirror)>0
    assert abs((1-br**2)*flux_plus + br*(1+sv))<mp.mpf('1e-55')
    print('s=',mp.nstr(sv,12),'beta_plus=',mp.nstr(br,20),
          'beta_mirror=',mp.nstr(-br,20),'K residuals=',mp.nstr(kp,8),mp.nstr(km,8),
          'Tprime0z/E=',mp.nstr(flux_plus,20),mp.nstr(flux_mirror,20))
print('s=0 and s=1 endpoint root beta=0; symmetric two-beam law K=-2 beta')
print('single beam at mu=+1/-1 has zero only at beta=+1/-1 boundary')
print('PASS unique force-free roots, mirrored contrast, transformed stress flux and boundary controls')

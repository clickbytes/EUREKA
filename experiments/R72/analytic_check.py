"""Exact and high-precision controls for R72/T01 and T03."""
import sympy as sp
import mpmath as mp

w=sp.symbols('w', positive=True)
u=4*w/(1+6*w+w**2)
A=w/(2*sp.pi*(1+6*w+w**2))
# TOV self-similar substitution: 2w(1-u)=u(1+w)^2/2.
assert sp.simplify(2*w*(1-u)-u*(1+w)**2/2)==0
assert sp.simplify(8*sp.pi*A-u)==0
ratio2=sp.simplify(4*w/u)
assert sp.simplify(ratio2-(1+6*w+w**2))==0
# Exact threshold sign factorization.
expr=sp.expand((1+6*w+w**2)-(1+sp.Rational(13,5)*w)**2)
assert sp.factor(expr)==sp.factor(sp.Rational(4,5)*w-sp.Rational(144,25)*w**2)
assert sp.solve(sp.Eq(expr,0),w)==[sp.Rational(5,36)]
# E9 derivative and pressure-ratio identity.
alpha=2*w/(1+w)
r=sp.symbols('r', positive=True)
N=r**alpha; P=w/r**2; eps=1/r**2
assert sp.simplify(sp.diff(sp.log(N),r)+sp.diff(P,r)/(eps+P))==0

mp.mp.dps=50
for ww in (mp.mpf('.01'),mp.mpf('.1'),mp.mpf(5)/36,mp.mpf('.5'),mp.mpf('1')):
    uu=4*ww/(1+6*ww+ww**2)
    rt=mp.sqrt(1+6*ww+ww**2)
    guard=1/(1+mp.mpf('2.6')*ww)
    assert 0<uu<mp.mpf(8)/9
    assert abs((4*ww/uu)-(rt**2))<mp.mpf('1e-45')
    sign=rt-(1+mp.mpf('2.6')*ww)
    if ww<mp.mpf(5)/36: assert sign>0
    elif ww==mp.mpf(5)/36: assert abs(sign)<mp.mpf('1e-45')
    else: assert sign<0
# Example values and E9 ratio.
ww=mp.mpf('.1'); true=1/mp.sqrt(1+6*ww+ww**2); guard=1/(1+mp.mpf('2.6')*ww)
assert true<guard
r1,r2=mp.mpf('1'),mp.mpf('3')
Nratio=(r2/r1)**(2*ww/(1+ww))
Pratio=(Pval:=r1**-2)/(r2**-2)
assert abs(Nratio-Pratio**(ww/(1+ww)))<mp.mpf('1e-45')
assert mp.mpf('0') < 2*ww/(1+ww) < 1
assert mp.mpf('1e-40')**(2*ww/(1+ww)) < mp.mpf('1e-3')
print('PASS exact TOV, compactness and pressure-route ratio identities')
print('PASS guard threshold w=5/36 and both sides; w=.1 true=',mp.nstr(true,12),'guard=',mp.nstr(guard,12))
print('PASS E9 annular lapse ratio and singular-centre limit')
print('normalized tolerance=1e-8; high-precision residuals <1e-45')

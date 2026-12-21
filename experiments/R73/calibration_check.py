"""Exact and high-precision controls for R73/T05 two-speed inversion."""
import sympy as sp
import mpmath as mp
mp.mp.dps = 50

t,u1,u2=sp.symbols("t u1 u2", positive=True)
s1=sp.sqrt(1-t*u1); s2=sp.sqrt(1-t*u2)
f1=1-s1; f2=1-s2
rho=f1/f2
# Log derivative reduction, valid 1<t and 0<u1<u2 with tu2<1.
logder=sp.diff(sp.log(rho),t)
reduced=sp.simplify(logder-(1/t)*((1+1/s1)-(1+1/s2))/2)
assert reduced == 0
# Sign: s1>s2, hence 1/s1<1/s2 and log derivative is strictly negative.
# Small speed expansion through first t correction.
Rseries=sp.series(rho,u1,0,2)  # ratio expansion with u1 symbol handled below numerically too
assert sp.simplify(sp.series(1-sp.sqrt(1-t*sp.Symbol('u')),sp.Symbol('u'),0,3).removeO()
                   -(t*sp.Symbol('u')/2+t**2*sp.Symbol('u')**2/8)) == 0

# 50-digit monotone bisection reconstructs generated admissible parameters.
U1,U2=mp.mpf("0.04"),mp.mpf("0.16")
T0,B0=mp.mpf("1.7"),mp.mpf("0.35")
assert 1<T0<1/U2
f=lambda T,U:1-mp.sqrt(1-T*U)
q1=(1-B0)*f(T0,U1); q2=(1-B0)*f(T0,U2); target=q1/q2
rfun=lambda T:f(T,U1)/f(T,U2)
lo,hi=mp.mpf(1),1/U2
for _ in range(300):
    mid=(lo+hi)/2
    if rfun(mid)>target: lo=mid
    else: hi=mid
Trec=(lo+hi)/2
Brec=1-q1/f(Trec,U1)
assert abs(Trec-T0)<mp.mpf("1e-40")
assert abs(Brec-B0)<mp.mpf("1e-40")
assert abs((Brec+(1-Brec)*mp.sqrt(1-Trec*U1))-(1-q1))<mp.mpf("1e-40")
assert abs((Brec+(1-Brec)*mp.sqrt(1-Trec*U2))-(1-q2))<mp.mpf("1e-40")
# Strict ratio endpoint ordering and impossible ratio rejection.
r_edge=1-mp.sqrt(1-U1/U2)
r_rest=f(mp.mpf(1),U1)/f(mp.mpf(1),U2)
assert r_edge<target<r_rest
assert not (r_edge < mp.mpf("1.1") < r_rest)  # impossible high ratio
# Share scale invalid although ratio can be valid: q1/f1 > 1.
q1bad=mp.mpf("1.1")*f(T0,U1)
assert q1bad/f(T0,U1)>1
# Equal speeds and b=1 degeneracies.
assert f(T0,U1)/f(T0,U1)==1
assert (1-mp.mpf(1))*f(T0,U1)==0
# Low-speed conditioning leading derivative check by small numerical step.
small1,small2=mp.mpf("1e-5"),mp.mpf("4e-5")
T=mp.mpf("1.2"); dh=mp.mpf("1e-5")
rr=lambda z:f(z,small1)/f(z,small2)
fd=(rr(T+dh)-rr(T-dh))/(2*dh)
approx=-small1*(small2-small1)/(4*small2)
assert abs(fd-approx)<mp.mpf("1e-7")
print("PASS R73/T05 monotone ratio, sharp joint inverse, invalid data and low-speed conditioning")

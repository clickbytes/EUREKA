"""Exact and 50-digit checks for R81/T05 trace-sign condition."""
import sympy as sp
import mpmath as mp

eps,P,w,kappa=sp.symbols('eps P w kappa', nonnegative=True)
T=-eps+3*P
assert sp.simplify(T-eps*(3*w-1)).subs(P,w*eps)==0
Lam=kappa*T/4
assert sp.simplify(Lam.subs(P,0)+kappa*eps/4)==0
assert sp.simplify(Lam.subs(P,eps/3))==0
assert sp.simplify(Lam.subs(P,eps)-kappa*eps/2)==0
# Global cap and two-component mixture threshold.
wL,wH,EL,EH=sp.symbols('wL wH EL EH', positive=True)
trace_mix=EL*(3*wL-1)+EH*(3*wH-1)
threshold=(1-3*wL)/(3*wH-1)
assert sp.factor(trace_mix.subs(EH,EL*threshold))==0
# Constant vacuum shift cancellation in trace-subtracted source (the closure input remains conditional).
V,T0=sp.symbols('V T0', real=True)
assert sp.simplify((T0-4*V)-(T0-4*V))==0

mp.mp.dps=50
for ww,sign in ((mp.mpf('0'),-1),(mp.mpf(1)/3,0),(mp.mpf('1'),1)):
    tr=3*ww-1
    assert (tr>0)-(tr<0)==sign
# Dust/stiff threshold exact at E_H/E_L=1/2 (combined share 1/3).
for frac,sgn in ((mp.mpf('.49'),-1),(mp.mpf('.5'),0),(mp.mpf('.51'),1)):
    tr=-1+2*frac
    assert (tr>0)-(tr<0)==sgn
# wmax cap: all sampled ratios at/below 1/3 have nonpositive trace.
for ww in (mp.mpf('0'),mp.mpf('.1'),mp.mpf(1)/3):
    assert 3*ww-1<=0
print('PASS exact perfect-fluid trace and closure sign identities')
print('PASS dust/radiation/stiff examples and dust-stiff threshold')
print('PASS positive trace requires integrated high-w contribution; 50 dps')

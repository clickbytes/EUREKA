"""Exact and SI controls for R78/T05."""
import sympy as sp
import mpmath as mp

Lam,H,aA,bA,aB,bB,c,delta=sp.symbols('Lam H aA bA aB bB c delta', positive=True)
mA=aA*Lam+bA*H; mB=aB*Lam+bB*H
sA=bA*H/mA; sB=bB*H/mB
# S2 derivative along H/Lambda at fixed Lambda.
assert sp.simplify(H*sp.diff(sp.log(mA/mB),H)-(sA-sB))==0
# P028/S3 scalar-action rest acceleration difference, direct exact chain rule.
X=sp.symbols('X', real=True); d=sp.Function('delta')(X)
ma=sp.Function('mA')(X); mb=sp.Function('mB')(X)
accdiff=-c**2*(sp.diff(sp.log(ma),X)-sp.diff(sp.log(mb),X))
assert sp.simplify(accdiff+c**2*sp.diff(sp.log(ma/mb),X))==0
# D3-008 adds differential exponent to coordinate-rate ratio gradient.
betaA,betaB,N=sp.symbols('betaA betaB N', positive=True)
ratio=sp.Function('q')(X)*N**(betaA-betaB)
assert sp.simplify(sp.diff(sp.log(ratio),X)-sp.diff(sp.log(sp.Function('q')(X)),X)-(betaA-betaB)*sp.diff(sp.log(N),X))==0

mp.mp.dps=50
c0=mp.mpf('299792458')
# Synthetic transition-sensitivity confound in SI.
grad=mp.mpf('1e-30')
sdiff=mp.mpf('0.4')-mp.mpf('0.4')
kdiff=mp.mpf('0.8')-mp.mpf('0.2')
da=-c0*c0*sdiff*grad
clk=kdiff*grad
resid=da+c0*c0*clk
assert da==0
assert abs(clk-mp.mpf('6e-31'))<mp.mpf('1e-50')
assert abs(c0*c0*clk-mp.mpf('5.392e-14'))<mp.mpf('1e-17')
assert abs(resid-mp.mpf('5.392e-14'))<mp.mpf('1e-17')
# Matching whole-mass and transition sensitivities restores the identity.
sdiff=mp.mpf('.7')-mp.mpf('.2'); kdiff=sdiff
assert abs((-c0*c0*sdiff*grad)+c0*c0*kdiff*grad)<mp.mpf('1e-45')
# Universal scale / no gradient limits.
assert -c0*c0*(mp.mpf('.4')-mp.mpf('.4'))*grad==0
assert -c0*c0*sdiff*mp.mpf('0')==0
print('PASS exact S2/S3 local gradient identity and D3-008 correction')
print('PASS SI confound: free-fall difference=0, clock-equivalent=',mp.nstr(c0*c0*clk,12),'m/s^2')
print('PASS matched-sensitivity, universal and zero-gradient controls')

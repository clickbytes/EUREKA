"""Finite-domain E8 lensing functional controls for R79/T05."""
import sympy as sp
import mpmath as mp

# Exact weak optical index and radial-varying-share derivative.
b,z=sp.symbols('b z', positive=True); U=sp.Function('U'); f=sp.Function('f')
r=sp.sqrt(b*b+z*z)
rho=sp.symbols('rho', positive=True)
Um_rho=(1-f(rho))*U(rho)
alpha_integrand=sp.simplify(-2*sp.diff(Um_rho.subs(rho,r),b))
expected=-2*b/r*sp.diff(Um_rho,rho).subs(rho,r)
assert sp.simplify(alpha_integrand-expected)==0
assert sp.simplify(sp.diff(Um_rho,rho)-((1-f(rho))*sp.diff(U(rho),rho)-sp.diff(f(rho),rho)*U(rho)))==0

mp.mp.dps=50
G=mp.mpf('6.67430e-11'); c=mp.mpf('299792458')
Mbar=mp.mpf('1e30'); gd=mp.mpf('1.20e-10')
rin=mp.mpf('1e20'); rout=mp.mpf('4e20'); impact=mp.mpf('2e20')
z1,z2=-mp.mpf('1e20'),mp.mpf('1e20')
def gbar(r): return G*Mbar/(r*r)
def gobs(r):
    gb=gbar(r)
    return gb/(-mp.expm1(-mp.sqrt(gb/gd)))
def Ufun(r): return mp.quad(gobs,[r,rout])/(c*c)
def path_r(z): return mp.sqrt(impact**2+z**2)
assert rin<=path_r(z1) and path_r(z2)<=rout
umax=Ufun(rin)
assert 0<umax<mp.mpf('1e-5')
def alpha_const(fshare):
    return 2*impact/c**2*mp.quad(lambda z:(1-fshare)*gobs(path_r(z))/path_r(z),[z1,z2])
a0=alpha_const(mp.mpf('0')); a1=alpha_const(mp.mpf('1')); a3=alpha_const(mp.mpf('.3'))
assert a0>0 and abs(a1)<mp.mpf('1e-45')
assert abs(a3-mp.mpf('.7')*a0)<mp.mpf('1e-45')
# Radially varying share f(r)=.4+.1*(r-rin)/(rout-rin), stays in [0,1].
def fvar(r): return mp.mpf('.4')+mp.mpf('.1')*(r-rin)/(rout-rin)
def fpvar(r): return mp.mpf('.1')/(rout-rin)
def avar():
    return 2*impact/c**2*mp.quad(lambda z:((1-fvar(path_r(z)))*gobs(path_r(z))+c*c*fpvar(path_r(z))*Ufun(path_r(z)))/path_r(z),[z1,z2])
av=avar()
assert 0<av<a0
# Same dynamical acceleration independent of decomposition; verify split g00 sum.
for rr in (rin,mp.mpf('2e20'),mp.mpf('3e20')):
    uu=Ufun(rr)
    for ff in (mp.mpf('0'),mp.mpf('1'),fvar(rr)):
        Us=ff*uu; Um=(1-ff)*uu
        g00=-(1-2*Us)*(1-2*Um)
        assert abs((g00+1)/2-uu)<mp.mpf('1e-10')
# Units/sign and finite-path check.
assert a0>0 and av>0 and a0<mp.mpf('1e-3')
print('PASS RAR finite-domain potential max=',mp.nstr(umax,10))
print('PASS lens angles all-metric=',mp.nstr(a0,12),'all-conformal=',mp.nstr(a1,6),'f=.3=',mp.nstr(a3,12))
print('PASS varying-share finite-path angle=',mp.nstr(av,12),'(includes f prime U term)')
print('50 dps; weak potential and finite-path controls')

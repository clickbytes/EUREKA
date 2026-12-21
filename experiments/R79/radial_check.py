"""50-digit controls for R79 T01-T02 historical RAR formula."""
import mpmath as mp
import sympy as sp

_u = sp.symbols("u", positive=True)
_F = _u**2/(1-sp.exp(-_u))
_expected = _u*sp.exp(_u)*(2*(sp.exp(_u)-1)-_u)/(sp.exp(_u)-1)**2
assert sp.simplify(sp.diff(_F,_u)-_expected)==0
mp.mp.dps=50
G=mp.mpf('6.67430e-11')
gdag=mp.mpf('1.20e-10')
Msun=mp.mpf('1.989e30')

def gobs(gbar):
    u=mp.sqrt(gbar/gdag)
    return gbar/(-mp.expm1(-u)) if u else mp.mpf(0)

def inverse(y):
    if y<0: raise ValueError('observed acceleration must be nonnegative')
    if y==0:return mp.mpf(0)
    # Solve u^2/(1-exp(-u))=y/gdag; bracket and bisect monotonically.
    lo=mp.mpf(0); hi=max(mp.mpf(1),y/gdag+1)
    for _ in range(220):
        mid=(lo+hi)/2
        val=mid**2/(-mp.expm1(-mid)) if mid else 0
        if val<y/gdag: lo=mid
        else: hi=mid
    u=(lo+hi)/2
    return gdag*u*u

def elasticity(u): return 1-u/(2*mp.expm1(u))

def mass_profile(r,M):
    rM=mp.sqrt(G*M/gdag); u=rM/r
    Meff=M/(-mp.expm1(-u))
    rho=M*u*mp.exp(-u)/(4*mp.pi*r**3*(-mp.expm1(-u))**2)
    return Meff,rho,rM

def main():
    u=mp.mpf('.7'); gb=gdag*u*u; y=gobs(gb)
    assert abs(inverse(y)-gb)<mp.mpf('1e-45')*gb
    assert elasticity(mp.mpf('1e-6'))>.499999 and elasticity(mp.mpf('100'))<1
    assert elasticity(mp.mpf('100'))>elasticity(mp.mpf('1e-6'))
    us,ul=mp.mpf('1e-6'),mp.mpf(100)
    low_ratio=gobs(gdag*us**2)/(gdag*us)
    high_ratio=gobs(gdag*ul**2)/(gdag*ul**2)
    assert abs(low_ratio-1)<mp.mpf('1e-6') and abs(high_ratio-1)<mp.mpf('1e-40')
    uc=mp.log(2); gc=gdag*uc**2
    assert abs(gb/gobs(gb)-(1-mp.exp(-u)))<mp.mpf('1e-45')
    assert abs(gc/gobs(gc)-mp.mpf('.5'))<mp.mpf('1e-45')
    assert abs(gobs(gc)/gc-2)<mp.mpf('1e-45')
    try: inverse(mp.mpf(-1))
    except ValueError: pass
    else: raise AssertionError('negative acceleration accepted')
    M=mp.mpf('1e11')*Msun; rM=mp.sqrt(G*M/gdag)
    for r in [rM/10,rM,100*rM]:
        Meff,rho,_=mass_profile(r,M)
        assert Meff>M and rho>0
        deriv=mp.diff(lambda rr:mass_profile(rr,M)[0],r)
        assert abs(deriv-4*mp.pi*r*r*rho)<mp.mpf('1e-35')*max(deriv,1)
    rv=100*rM
    Meff,rho,_=mass_profile(rv,M)
    v2=rv*gobs(G*M/rv**2)
    v2lim=mp.sqrt(G*M*gdag)
    assert abs(v2/v2lim-1)<mp.mpf('.011')
    print('PASS monotone inverse, elasticity, limits and equal-share crossing')
    print('PASS spherical effective mass, density and far-field speed')
    print('equal-share gbar,gobs =',mp.nstr(gc,18),mp.nstr(gobs(gc),18))
    print('elasticity limits =',mp.nstr(elasticity(mp.mpf('1e-6')),18),mp.nstr(elasticity(mp.mpf(100)),18))
    print('low/high asymptotic ratios =',mp.nstr(low_ratio,18),mp.nstr(high_ratio,18))
    print('SI M,rM,r=100rM,Meff,rho,v =',mp.nstr(M,12),mp.nstr(rM,12),mp.nstr(rv,12),mp.nstr(Meff,12),mp.nstr(rho,12),mp.nstr(mp.sqrt(v2),12))
    print('asymptotic speed =',mp.nstr(mp.sqrt(v2lim),12))

if __name__=='__main__':main()

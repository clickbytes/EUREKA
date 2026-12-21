"""Independent exact and 50-digit checks for R73/T03–T04."""
import sympy as sp
import mpmath as mp

la,p,m,k,th,c=sp.symbols('la p m k th c', positive=True)
E=sp.sqrt(p**2+m**2)
# Derive phase expansion by matching cos(omega) through order lambda^4.
a3=-p**2*m**2/(6*E)
omega=la*E+la**3*a3
res=sp.series(sp.cos(omega)-sp.cos(la*p)*sp.cos(la*m),la,0,6).removeO()
assert sp.simplify(sp.expand(res).coeff(la,2))==0
assert sp.simplify(sp.expand(res).coeff(la,4))==0
v2=sp.simplify(sp.diff(a3,p))
D2=sp.simplify(sp.diff(a3,m))
assert sp.simplify(v2 + m**2*p*(p**2+2*m**2)/(6*E**3))==0
assert sp.simplify(D2 + p**2*m*(2*p**2+m**2)/(6*E**3))==0
# Exact walk derivatives and norm slack.
Om=sp.acos(sp.cos(k)*sp.cos(th))
vv=sp.sin(k)*sp.cos(th)/sp.sin(Om)
DD=sp.cos(k)*sp.sin(th)/sp.sin(Om)
assert sp.trigsimp(DD**2+vv**2/sp.cos(th)**2-1)==0
assert sp.trigsimp(DD**2+vv**2-1+vv**2*sp.tan(th)**2)==0
# D1-084 transformed momentum identities, including P=sin k and linear P.
P=sp.Function('P')(k); Pp=sp.diff(P,k); H=sp.sqrt(P**2+m**2)
R=m/H; vel=P*Pp/H
assert sp.simplify(R**2+(vel/Pp)**2-1)==0
Ps=sp.sin(k); Hs=sp.sqrt(Ps**2+m**2); vs=sp.diff(Hs,k)
assert sp.trigsimp((m/Hs)**2+(vs/sp.cos(k))**2-1)==0
Pl=c*k; Hl=sp.sqrt(Pl**2+m**2); vl=sp.diff(Hl,k)
assert sp.simplify((m/Hl)**2+(vl/c)**2-1)==0

mp.mp.dps=50
for pp,mm in ((mp.mpf('.7'),mp.mpf('1.1')),(mp.mpf('0'),mp.mpf('.8')),(mp.mpf('1.3'),mp.mpf('.2'))):
    E0=mp.sqrt(pp**2+mm**2)
    for lam in (mp.mpf('.01'),mp.mpf('.005')):
        f=lambda P0,M0: mp.acos(mp.cos(lam*P0)*mp.cos(lam*M0))
        phase=f(pp,mm)
        approx=lam*E0-lam**3*pp**2*mm**2/(6*E0)
        assert abs(phase-approx)<mp.mpf('1e-8')
        # exact derivatives from D1-043
        kk,tt=lam*pp,lam*mm; ss=mp.sin(phase)
        v=mp.sin(kk)*mp.cos(tt)/ss
        D=mp.cos(kk)*mp.sin(tt)/ss
        slack=-v*v*mp.tan(tt)**2
        assert abs(D*D+v*v-1-slack)<mp.mpf('1e-45')
        if pp:
            assert abs(slack/lam**2+pp**2*mm**2/E0**2)<mp.mpf('.001')
# P=sin k numerical values and zero derivative endpoint.
for kk in (mp.mpf('.2'),mp.mpf('.8')):
    mm=mp.mpf('.6'); pp=mp.sin(kk); h=mp.sqrt(pp**2+mm**2)
    v=pp*mp.cos(kk)/h; R=mm/h
    assert abs(R**2+(v/mp.cos(kk))**2-1)<mp.mpf('1e-45')
kk=mp.pi/2; mm=mp.mpf('.6'); pp=mp.sin(kk); h=mp.sqrt(pp**2+mm**2)
assert abs(pp*mp.cos(kk)/h)<mp.mpf('1e-45')
assert abs((mm/h)**2+pp**2/h**2-1)<mp.mpf('1e-45')
print('PASS exact phase/rate expansions and lattice norm slack')
print('PASS 50-digit continuum phase, signed/rest controls and leading slack')
print('PASS nonlinear P=sin(k), Pprime=0 endpoint, and linear P control')
print('normalized tolerance=1e-8; exact identities symbolic')

"""Exact and 50-digit controls for R80/T02 and T05."""
import sympy as sp
import mpmath as mp

# Symbolic loss-law separation, constant g and power-law exponent cases.
M,M0,Mf,G,hb,c,g,g0,Mref,q=sp.symbols('M M0 Mf G hbar c g g0 Mref q', positive=True)
t_const=G**2/(g*hb*c**4)*(M0**3-Mf**3)/3
phi_const=G**2/(g*hb**2*c**2)*(M0**4-Mf**4)/4
assert sp.diff(t_const,M0)==G**2*M0**2/(g*hb*c**4)
assert sp.diff(phi_const,M0)==G**2*M0**3/(g*hb**2*c**2)
# q=1 power law gives quadratic lifetime and cubic phase for zero cutoff.
tq=G**2*Mref/(g0*hb*c**4)*(M0**2-Mf**2)/2
phiq=G**2*Mref/(g0*hb**2*c**2)*(M0**3-Mf**3)/3
assert sp.simplify(sp.diff(tq,M0)-G**2*Mref*M0/(g0*hb*c**4))==0
assert sp.simplify(sp.diff(phiq,M0)-G**2*Mref*M0**2/(g0*hb**2*c**2))==0

# Dust+Lambda antiderivative.
a,Om,Ol=sp.symbols('a Om Ol', positive=True)
integrand=a**2/(Om+Ol*a**3)**2
anti=-1/(3*Ol*(Om+Ol*a**3))
assert sp.simplify(sp.diff(anti,a)-integrand)==0
assert sp.simplify((Om*(anti.subs(a,1)-sp.limit(anti,a,0))-sp.Rational(1,3)).subs(Ol,1-Om))==0

mp.mp.dps=50
# Hawking law constant g and variable power-law controls.
Gv=mp.mpf('6.67430e-11'); cv=mp.mpf('299792458'); hbv=mp.mpf('1.054571817e-34')
M0v=mp.mpf('1e12'); Mfv=M0v/10; gv=mp.mpf('2.5')
tq_num=Gv**2/(gv*hbv*cv**4)*(M0v**3-Mfv**3)/3
ph_num=Gv**2/(gv*hbv**2*cv**2)*(M0v**4-Mfv**4)/4
assert tq_num>0 and ph_num>0
# Exact g(M)=g0*M/Mref quadratures.
g0v=mp.mpf('2'); Mrefv=mp.mpf('1e12')
tvar=Gv**2*Mrefv/(g0v*hbv*cv**4)*(M0v**2-Mfv**2)/2
phvar=Gv**2*Mrefv/(g0v*hbv**2*cv**2)*(M0v**3-Mfv**3)/3
int_t=Gv**2/(hbv*cv**4)*mp.quad(lambda mm:mm**2/(g0v*mm/Mrefv),[Mfv,M0v])
int_p=Gv**2/(hbv**2*cv**2)*mp.quad(lambda mm:mm**3/(g0v*mm/Mrefv),[Mfv,M0v])
assert abs(tvar-int_t)/tvar<mp.mpf('1e-45')
assert abs(phvar-int_p)/phvar<mp.mpf('1e-45')
# Pinned C-0002 H0 and density fractions.
H0=mp.mpf('67.4e3')/mp.mpf('3.0857e22'); Om0=mp.mpf('.315'); Ol0=mp.mpf('.685')
t0=mp.mpf('13.8e9')*mp.mpf('3.156e7')
Msnap=Om0*cv**3/(2*Gv*H0)
phi_snap=Msnap*cv**2*t0/hbv
phi_int=cv**5/(6*Gv*hbv*H0**2)
ratio=phi_int/phi_snap
cycles_snap=phi_snap/(2*mp.pi); cycles_int=phi_int/(2*mp.pi)
assert abs(ratio-1/(3*Om0*H0*t0))<mp.mpf('1e-45')
# Exact age for flat dust+Lambda and associated ratio.
Hage=2/(3*mp.sqrt(Ol0))*mp.asinh(mp.sqrt(Ol0/Om0))
tage=Hage/H0
ratio_age=1/(3*Om0*Hage)
# Independent quadrature of the FLRW integrand.
I=Om0*cv**3/(2*Gv*H0**2)*mp.quad(lambda aa:aa**2/(Om0+Ol0*aa**3)**2,[0,1])
assert abs(I-cv**3/(6*Gv*H0**2))/(cv**3/(6*Gv*H0**2))<mp.mpf('1e-45')
assert abs((phi_int/(cv**2/hbv))-I)/I<mp.mpf('1e-45')
print('PASS constant and variable-g exact loss integrals; phase versus cycles')
print('PASS C-0002 snapshot phase=',mp.nstr(phi_snap,12),'cycles=',mp.nstr(cycles_snap,12))
print('PASS integrated Hubble-sphere phase=',mp.nstr(phi_int,12),'cycles=',mp.nstr(cycles_int,12),'ratio=',mp.nstr(ratio,12))
print('flat dust+Lambda exact age Gyr=',mp.nstr(tage/mp.mpf('3.156e16'),10),'ratio=',mp.nstr(ratio_age,12))
print('50 dps; normalized tolerance=1e-8')

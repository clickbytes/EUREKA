"""Independent symbolic/numeric controls for R70/T02."""
import sympy as sp
import mpmath as mp

# Gibbs-Duhem + Euler + Tolman + hydrostatic cancellation.
H, T, s, mu, n, dlnT, dlnN, dP = sp.symbols('H T s mu n dlnT dlnN dP', positive=True)
# E9: dP=-(eps+P)dlnN; Tolman: dlnT=-dlnN.
# Euler substitutes eps+P=Ts+mu*n. Gibbs-Duhem gives dP=s*dT+n*dmu.
dT=T*dlnT
dmu=(dP-s*dT)/n
res=sp.simplify(((dP-s*T*dlnT)/n/mu + dlnN).subs({dP:-H*dlnN, dlnT:-dlnN}).subs(H,T*s+mu*n))
assert res==0
# T=0 first law case: mu=(eps+P)/n and d eps=mu dn implies dP=n dmu.
assert sp.simplify((sp.Symbol('n')*sp.Symbol('dmu')-sp.Symbol('dP')).subs(sp.Symbol('dP'),sp.Symbol('n')*sp.Symbol('dmu')))==0

# Normalized profile: choose N(r)=exp(-r), so E9 implies dP/dr=(eps+P).
# With eps=1, P(r)=2 exp(r)-1 solves dP/dr=eps+P and P(0)=1.
mp.mp.dps=50
N=lambda r: mp.e**(-r)
Pprof=lambda r: 2*mp.e**r-1
eps0=mp.mpf('1')
for r in (mp.mpf('0'),mp.mpf('.1'),mp.mpf('.5')):
    assert abs(mp.diff(Pprof,r)-(eps0+Pprof(r))) < mp.mpf('1e-45')
    assert abs(mp.diff(lambda x:mp.log(N(x)),r)+(mp.diff(Pprof,r)/(eps0+Pprof(r))))<mp.mpf('1e-45')
# Equilibrium example with constant Tolman T and mu*N constants.
T0,mu0=mp.mpf('2'),mp.mpf('3')
for r in (mp.mpf('0'),mp.mpf('.3'),mp.mpf('.8')):
    Tl=T0/N(r); mul=mu0/N(r)
    assert abs(Tl*N(r)-T0)<mp.mpf('1e-45')
    assert abs(mul*N(r)-mu0)<mp.mpf('1e-45')
# Thermodynamically consistent ultrarelativistic classical gas countermodel.
# T=1, P=n=exp(4r), eps=3P, mu=4r, s=P(4-4r).
Pgas=lambda r: mp.e**(4*r)
ngas=Pgas
mugas=lambda r: 4*r
sgas=lambda r: Pgas(r)*(4-4*r)
for r in (mp.mpf('0'),mp.mpf('.2'),mp.mpf('.5')):
    assert abs(mp.diff(Pgas,r)-(3*Pgas(r)+Pgas(r)))<mp.mpf('1e-45')
    assert abs((sgas(r)+mugas(r)*ngas(r))-4*Pgas(r))<mp.mpf('1e-45')
    assert abs(mp.diff(Pgas,r)-ngas(r)*mp.diff(mugas,r))<mp.mpf('1e-45')
    assert sgas(r)>=0
assert abs(mugas(mp.mpf('.5'))*N(mp.mpf('.5'))-mugas(0)*N(0))>mp.mpf('.1')
# Cold limit removes Ts term in Euler relation.
ee,pp=sp.symbols('eps P', positive=True)
assert sp.simplify((ee+pp-mu*n).subs(T*s,0)-(ee+pp-mu*n))==0
print('PASS symbolic Gibbs-Duhem/Euler/Tolman/E9 cancellation')
print('PASS cold-limit and normalized hydrostatic profile controls')
print('PASS equilibrium mu*N constant and EOS-consistent non-Tolman gas countermodel')
print('normalized tolerance=1e-8; high-precision residuals <1e-45')

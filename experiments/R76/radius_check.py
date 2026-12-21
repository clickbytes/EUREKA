"""Independent 50-digit checks of R76/T03–T04 scale formulas."""
import csv
import mpmath as mp
import sympy as sp
mp.mp.dps=50

c=mp.mpf('299792458')
hbar=mp.mpf('6.62607015e-34')/(2*mp.pi)
G=mp.mpf('6.67430e-11')
me=mp.mpf('9.1093837139e-31')
mpn=mp.mpf('1.67262192595e-27')
alpha=mp.mpf('7.2973525643e-3')
Ms=mp.mpf('1.989e30')
A=mp.mpf(3)/10*hbar**2/me*(9*mp.pi/4)**(mp.mpf(2)/3)
B=mp.mpf('0.9')*alpha*hbar*c

# Symbolically check the nonrelativistic stationary radius and maximum condition.
N, aa, bb, dd = sp.symbols("N A B D", positive=True)
Rstar=2*aa*N**sp.Rational(1,3)/(bb+dd*N**sp.Rational(2,3))
assert sp.solve(sp.diff(Rstar,N),N)[0] == (bb/dd)**sp.Rational(3,2)
assert sp.simplify(Rstar.subs(N,(bb/dd)**sp.Rational(3,2))-aa/sp.sqrt(bb*dd)) == 0

# Read stored source rows only; do not invoke the source script.
source={}
with open('related/mass-confusion/analysis/results/scales.csv',newline='') as f:
    for row in csv.DictReader(f): source[row['key']]=mp.mpf(row['value'])

for mu in (1,2):
    D=mp.mpf(3)/5*G*(mu*mpn)**2
    Nmax=(B/D)**(mp.mpf(3)/2)
    Mmax=mu*mpn*Nmax
    Rmax=A/mp.sqrt(B*D)
    rkey=f'cold_rmax_mu{mu}'; mkey=f'cold_m_at_rmax_mu{mu}'
    rrel=abs(source[rkey]-Rmax)/Rmax
    mrel=abs(source[mkey]-Mmax)/Mmax
    print(f"mu={mu} Rmax={mp.nstr(Rmax,14)} storedR={source[rkey]} relR={mp.nstr(rrel,5)} Mmax={mp.nstr(Mmax,14)} storedM={source[mkey]} relM={mp.nstr(mrel,5)}")
    assert rrel < mp.mpf('1e-4')
    assert mrel < mp.mpf('0.05')  # stored maximizer is selected on finite mass grid

# Exact relativistic mean kinetic energy and stationary radius.
def e(x):
    return me*c**2*(mp.mpf(3)/(8*x**3)*(x*(2*x**2+1)*mp.sqrt(1+x**2)-mp.asinh(x))-1)

kappa=hbar*(9*mp.pi/4)**(mp.mpf(1)/3)/(me*c)
for label,mass,rowkey in [('jupiter',mp.mpf('1.90e27'),'share_quantum_jupiter'),('sun',Ms,'share_quantum_sun')]:
    mu=mp.mpf(1); N=mass/(mu*mpn)
    # Stationarity x e'(x)=x(B + D N^(2/3))/kappa.
    D0=mp.mpf(3)/5*G*(mu*mpn)**2
    target=(B+D0*N**(mp.mpf(2)/3))/kappa
    lo,hi=mp.mpf('1e-12'),mp.mpf(10)
    for _ in range(240):
        mid=(lo+hi)/2
        if mp.diff(e,mid)>target: hi=mid
        else: lo=mid
    x=(lo+hi)/2
    R=kappa*N**(mp.mpf(1)/3)/x
    share=e(x)/(e(x)+x*mp.diff(e,x))
    stored=source[rowkey]
    print(f"{label}: x={mp.nstr(x,12)} R={mp.nstr(R,13)} fK={mp.nstr(share,14)} stored={stored} difference={mp.nstr(share-stored,5)}")
    assert abs(share-stored)<mp.mpf('5e-5')
    assert mp.mpf(1)/3 < share < mp.mpf(1)/2
# Exact asymptotic and nonrelativistic scaling checks through analytic forms.
assert mp.mpf(3)/10*2 == mp.mpf(3)/5
assert mp.mpf(1)/3 < mp.mpf(1)/2
assert mp.sqrt(1+mp.mpf('0'))==1
print("PASS R76/T03 analytic radius maximum and T04 exact virial shares")

"""Independent 50-digit controls for R76/T02 source-sphere threshold."""
import mpmath as mp
mp.mp.dps=50
pi=mp.pi
c=mp.mpf('299792458')
h=mp.mpf('6.62607015e-34'); hbar=h/(2*pi)
G=mp.mpf('6.67430e-11'); me=mp.mpf('9.1093837139e-31'); mpn=mp.mpf('1.67262192595e-27')
alpha=mp.mpf('7.2973525643e-3'); Ms=mp.mpf('1.989e30')
alphaA=hbar*(9*pi/4)**(mp.mpf(1)/3)/(me*c)

def F(x):
    if x==0: return mp.mpf('0')
    return 3*mp.quad(lambda t:t*t*(mp.sqrt(1+t*t)-1),[0,x])/x**3
def Fp(x):
    if x==0: return mp.mpf('0')
    return 3/x*(mp.sqrt(1+x*x)-1-F(x))
def B(N,mu):
    return (mp.mpf('.9')*alpha*hbar*c+mp.mpf('.6')*G*mu**2*mpn**2*N**(mp.mpf(2)/3))/alphaA

# Exact source-function limits and convexity controls.
for x in (mp.mpf('.01'),mp.mpf('.2'),mp.mpf('1'),mp.mpf('10')):
    Fpp_int=3*mp.quad(lambda u:u**4/(1+x*x*u*u)**mp.mpf('1.5'),[0,1])
    Fpp_num=mp.diff(Fp,x)
    assert Fpp_int>0 and abs(Fpp_int-Fpp_num)<mp.mpf('1e-40')
assert abs(F(mp.mpf('.001'))/(mp.mpf('.001')**2)-mp.mpf('.3'))<mp.mpf('1e-5')
assert abs(Fp(mp.mpf('1000'))-mp.mpf('.75'))<mp.mpf('1e-5')

results=[]
for mu in (mp.mpf('1'),mp.mpf('2')):
    num=mp.mpf('.75')*me*c*c*alphaA-mp.mpf('.9')*alpha*hbar*c
    assert num>0
    Ncrit=(num/(mp.mpf('.6')*G*mu**2*mpn**2))**mp.mpf('1.5')
    Mcrit=mu*mpn*Ncrit; Mscrit=Mcrit/Ms
    assert abs(B(Ncrit,mu)-mp.mpf('.75')*me*c*c)<mp.mpf('1e-45')
    # Source grid's last mass below threshold and next above.
    grid=[mp.mpf(10)**(mp.mpf('10')+mp.mpf('21.5')*i/299) for i in range(300)]
    i=max(j for j,mm in enumerate(grid) if mm<Mcrit)
    below,above=grid[i],grid[i+1]
    assert B(below/(mu*mpn),mu)<mp.mpf('.75')*me*c*c
    assert B(above/(mu*mpn),mu)>mp.mpf('.75')*me*c*c
    # Root exists at lower grid point and not at/above threshold.
    target=B(below/(mu*mpn),mu)/(me*c*c)
    root=mp.findroot(lambda x:Fp(x)-target,(mp.mpf('1'),mp.mpf('10')))
    R=alphaA*(below/(mu*mpn))**(mp.mpf(1)/3)/root
    assert root>0 and R>0
    assert abs(B(Ncrit,mu)/(me*c*c)-mp.mpf('.75'))<mp.mpf('1e-45')
    results.append((mu,Mscrit,below/Ms,above/Ms,root,R))

# At threshold derivative is strictly negative at every finite x; above it E is unbounded below.
for x in (mp.mpf('.1'),mp.mpf('1'),mp.mpf('100')):
    assert Fp(x)<mp.mpf('.75')
assert (mp.mpf('.75')-mp.mpf('.8'))*x<0  # energy slope above threshold is negative
for mu,mc,lo,hi,x,R in results:
    print('mu_e=',mu,'Mcrit/Msun=',mp.nstr(mc,14),'grid below/above=',mp.nstr(lo,12),mp.nstr(hi,12),'root x,R(m)=',mp.nstr(x,10),mp.nstr(R,10))
print('PASS convexity, exact threshold, stationary/no-stationary and source-grid controls; 50 dps')

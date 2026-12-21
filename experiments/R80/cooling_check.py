"""Historical fixed-M crossing and conditional net-absorption bound."""
import mpmath as mp
mp.mp.dps = 50
G=mp.mpf('6.67430e-11'); c=mp.mpf('299792458')
h=mp.mpf('6.62607015e-34'); hb=h/(2*mp.pi)
kb=mp.mpf('1.380649e-23'); T0=mp.mpf('2.725')
H=mp.mpf('67.4e3')/mp.mpf('3.0857e22')*mp.sqrt(mp.mpf('.685'))
Ms=mp.mpf('1.989e30'); yr=mp.mpf('3.156e7')
A=hb*c**3/(8*mp.pi*G*kb)
K=hb*c**4/(15360*mp.pi*G**2); B=K/A**4
for m,expected in [('1',309),('4e6',575),('1e9',672),('2.7e11',770)]:
    M=mp.mpf(m)*Ms
    assert abs((-K/M**2+B*M**2*(A/M)**4)/(K/M**2))<mp.mpf('1e-45')
    t0=mp.log(T0*M/A)/H
    zeta=B*M*T0**4/(4*H)
    assert abs(t0/(yr*10**9)-expected)<1
    assert zeta<1
    shift=-mp.log1p(-zeta)/H
    bound_mass=M/(1-zeta)
    tn=t0+shift
    assert abs(T0*mp.exp(-H*tn)*bound_mass/A-1)<mp.mpf('1e-45')
    print(m,'fixed crossing Gyr',mp.nstr(t0/yr/10**9,12),'zeta',mp.nstr(zeta,12),'shift bound yr',mp.nstr(shift/yr,12))
print('PASS historical fixed-mass crossing and bounded toy absorption')

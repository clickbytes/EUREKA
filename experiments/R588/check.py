"""Recompute published summaries and dimensional controls without stellar tracks."""
from math import pi, sqrt
from pathlib import Path
import json
import re
from sympy import symbols, simplify, Rational, integrate, sqrt as root_sym

root=Path(__file__).resolve().parents[2]
for card in json.loads((root/'translation/D7.json').read_text())['cards']:
    body=Path(__file__).with_name(card['id']+'.md').read_text()
    assert set(map(int,re.findall(r'\*\*L([0-9]+)',body)))==set(range(11)), card['id']
    assert set(card['reviewed'])=={'1','2'}
print('PASS historical scope fixed, L0 to L10 in all five notes')

def close(a,b,d):
    assert abs(a-b)<d,(a,b)
mass=7.4957**2*2.4761/(.3789**3*50.1284**2)
c=299792458
G=6.67430e-11
cap=sqrt(3*pi)*2.01824/2*(1.054571817e-34*c/G)**1.5/(2*1.67262192369e-27)**2/1.98847e30
close(mass,1.01777,5e-6)
close(cap,1.4353,5e-5)
close(mass/cap,.7091,5e-5)
print('PASS D7-01 binary mass, ideal ceiling and composition-dependent fraction',mass,cap,mass/cap)
lum=4*pi*149597870700**2*1360.8
close(lum/1e26,3.82697,.000005)
close(lum*4567.30e6*31557600/1e43,5.51593,.000005)
print('PASS D7-02 instantaneous power and constant-history illustration',lum)
x,y,k=symbols('x y k',positive=True)
assert simplify(integrate(x**3/k,(x,0,y))-y**4/(4*k))==0
assert Rational(1,3)/Rational(1,4)==Rational(4,3)
close(7.8/10**(1/3),3.62044,.00001)
print('PASS D7-03 finite phase integral, initial rate error and template scale')
power=4*pi*(7.6*3.08567758149e21)**2*5.39e-8
rel=sqrt((.12/5.39)**2+(.8/7.6)**2)
proxy=power*.2/(4*pi*1.3271244e26*c*100)
close(proxy,1.49,.001)
close(rel,.10759,.00001)
print('PASS D7-04 conditional power, two input cost and opacity-conditioned proxy',power,rel,proxy)
t0=1.3271244e20/c**3
orb=4*pi**2*3.97755607**3/(t0*(86400*4.76694461936)**2)
pulsar=sqrt((.253*.99908)**3/orb)-.253
close(orb,.00297338704,5e-12)
close(pulsar,2.07753,.000005)
assert 1.95<pulsar
assert simplify((x**3/root_sym(4*y))/(x**3/root_sym(y)))==Rational(1,2)
print('PASS D7-05 range in microseconds, orbital function and central mass, support alias',1e6*t0*.253,orb,pulsar)

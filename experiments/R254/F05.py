"""F05 checks: Sirius B against the two cold electron gases."""
import sys
from pathlib import Path
from fractions import Fraction
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import I, iv, mp, mpf, solve, show

hb, c, G = iv.mpf('1.054571817e-34'), iv.mpf(299792458), iv.mpf('6.67430e-11')
u, me = iv.mpf('1.66053906660e-27'), iv.mpf('9.1093837015e-31')
Msun = iv.mpf('1.3271244e20')/G
Rsun = iv.mpf('6.957e8')
A = me**4*c**5/(24*iv.pi**2*hb**3)
B = 2*u*me**3*c**3/(3*iv.pi**2*hb**3)


def chand(a):
    """Mass and radius (solar) of the massive cold gas with a = 1/y_c^2."""
    eta, q = solve(('chand', a))
    alpha = iv.sqrt(2*A/(iv.pi*G))*iv.sqrt(I(a))/B
    mass = 4*iv.pi/B**2*(2*A/(iv.pi*G))**iv.mpf(1.5)*q
    return mass/Msun, alpha*eta/Rsun


# rational brackets chosen beforehand; the enclosures below certify what they give
rows = [chand(Fraction(a)) for a in ('0.1412', '0.1350', '0.1290')]
for M, R in rows:
    print('M/Msun', show(M, 7), 'R/Rsun', show(R, 7))
(m1, r1), (m2, r2), (m3, r3) = rows
assert m1.b < mpf('1.007') and m3.a > mpf('1.029')      # they cover 1.018 +- 0.011
assert mpf('1.01') < m2.a and m2.b < mpf('1.03')
assert mpf('0.0078') < r3.a and r1.b < mpf('0.0083')

# nonrelativistic electrons at the same mass
K5 = iv.exp(2*iv.log(3*iv.pi**2)/3)*hb**2/(5*me*iv.exp(5*iv.log(2*u)/3))
xi, q = solve(('half',))
MR3 = 4*iv.pi*q*xi**3*(5*K5/(8*iv.pi*G))**3
Rnr = iv.exp(iv.log(MR3/(iv.mpf('1.018')*Msun))/3)/Rsun
print('nonrelativistic R/Rsun', show(Rnr, 7))
assert Rnr.a > mpf('0.0126') and Rnr.b < mpf('0.0128')
observed, err = mpf('0.008098'), mpf('0.000046')
assert Rnr.a > observed + 50*err                         # control: excluded
assert r3.a < observed < r1.b                            # massive gas: compatible
print('PASS F05')

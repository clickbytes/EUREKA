"""F02 checks: the constant and its proven enclosure."""
from fractions import Fraction
import sys
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import I, iv, mp, mpf, solve, show

hbar, c, G, m, mu_e = sp.symbols('hbar c G m mu_e', positive=True)
K = (3*sp.pi**2)**sp.Rational(1, 3)*hbar*c/(4*(mu_e*m)**sp.Rational(4, 3))
w = sp.symbols('omega', positive=True)
M = 4*sp.pi*(K/(sp.pi*G))**sp.Rational(3, 2)*w
target = sp.sqrt(3*sp.pi)/2*w*(hbar*c/G)**sp.Rational(3, 2)/(mu_e*m)**2
assert abs(sp.N((M/target).subs({hbar: 2, c: 3, G: 5, m: 7, mu_e: 11, w: 13}), 40) - 1) < 1e-30

# control of the integrator on an exact solution (n=5): q = r^3/(3 (1+r^2/3)^(3/2))
from common import start, step
r = mpf(1)/10**6
y, q = start(('poly', 5), r)
h = r/8
while r < 2:
    h = min(mpf('0.1'), r/8, 2*h)
    y, q = step(('poly', 5), r, h, y, q)
    r += h
exact_y = 1/iv.sqrt(1 + iv.mpf(r)**2/3)
exact_q = iv.mpf(r)**3/3*exact_y**3
for box, val in ((y, exact_y), (q, exact_q)):
    assert box.a <= val.a and val.b <= box.b and box.delta < mpf('1e-7')

xi1, om = solve(('poly', 3))
assert xi1.a > mpf('6.89684') and xi1.b < mpf('6.89686')
assert om.a > mpf('2.0182359') and om.b < mpf('2.0182360')
assert om.b < mpf('2.0183') and om.a > mpf('2.0182')

# independent analytic brackets (no integration): uniform ball above
pref = iv.sqrt(3*iv.pi)/2
C = iv.mpf(3)/4*iv.exp(iv.log(3*iv.pi**2)/3)          # energy density C n^(4/3), hbar c=1
ball = iv.mpf(6)/5*iv.exp(iv.log(4*iv.pi/3)/3)        # D/(N^(2/3) int n^(4/3))
upper = (2*C/ball)**iv.mpf(1.5)                       # N* <= (2C/(G m^2 ball))^(3/2)
assert (upper/pref).a > om.b and (upper/pref).b < mpf('2.43')

hb, cc, GG = iv.mpf('1.054571817e-34'), iv.mpf(299792458), iv.mpf('6.67430e-11')
mu = iv.mpf('1.66053906660e-27')
Msun = iv.mpf('1.3271244e20')/GG
Mstar = pref*om*(hb*cc/GG)**iv.mpf(1.5)/(2*mu)**2
assert (Mstar/Msun).a > mpf('1.4562') and (Mstar/Msun).b < mpf('1.4564')
print('xi1', show(xi1), 'omega', show(om), 'M*/Msun(mu_e=2)', show(Mstar/Msun, 7))
print('PASS F02')

"""E-016. Exact branch, dimensions and rational checks of printed source constants."""
from fractions import Fraction as Q
import sympy as s

x, t = s.symbols("x t", positive=True)
Fterm = 3*t**2*(s.sqrt(1+x*x*t*t)-1)
assert s.simplify(Fterm.diff(x, 2)-3*t**4/(1+x*x*t*t)**s.Rational(3, 2)) == 0
assert s.integrate(3*t**3, (t, 0, 1)) == s.Rational(3, 4)
assert s.integrate(3*x*t**4, (t, 0, 1)) == 3*x/5
# SI dimensions encoded as powers of kg, m, s.
kg, length, time = s.symbols("kg length time", positive=True)
J, cdim = kg*length**2/time**2, length/time
hbar, Gdim = J*time, length**3/(kg*time**2)
A0 = hbar/(kg*cdim)
assert A0 == length and hbar*cdim/A0 == Gdim*kg**2/A0 == J

# Machin identity for pi. Alternating partial sums give strict rational bounds.
def atan_bounds(d):
    lower = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(20))
    return lower, lower + Q(1, 41*d**41)


l, h = atan_bounds(5)
L, H = atan_bounds(239)
pi_lo, pi_hi = 16*l - 4*H, 16*h - 4*L
u_lo, u_hi = Q("1.91915829267751300662"), Q("1.91915829267751300663")
assert u_lo**3 < 9*pi_lo/4 < 9*pi_hi/4 < u_hi**3
alpha = Q("7.2973525643e-3")
assert Q(9, 10)*alpha/u_hi > Q(3, 5000)  # maximal F' below switch
G, proton, solar = map(Q, ("6.67430e-11", "1.67262192595e-27", "1.989e30"))


def mass_squared(u, pi, mu):
    hc = Q("6.62607015e-34")*299792458/(2*pi)
    n23 = hc*(3*u/4 - 9*alpha/10)/(Q(3, 5)*G*(mu*proton)**2)
    return (mu*proton/solar)**2*n23**3


lo, hi = Q("1.7092215106866"), Q("1.7092215106867")
assert lo**2 < mass_squared(u_lo, pi_hi, 2) < mass_squared(u_hi, pi_lo, 2) < hi**2
assert mass_squared(u_lo, pi_hi, 1) == 16*mass_squared(u_lo, pi_hi, 2)
for value, percent in [("1.566", "9.15"), ("1.56558356528", "9.17")]:
    base = Q(value)
    assert Q(percent)-Q(1, 200) < 100*(lo/base-1) < 100*(hi/base-1) < Q(percent)+Q(1, 200)
# Exact adjacent grid masses via 598th powers, no grid scan.
for mu, i in [(1, 293), (2, 285)]:
    a, b = lo*solar*Q(4,mu**2), hi*solar*Q(4,mu**2)
    assert 10**(5980+43*i) < a**598 < b**598 < 10**(5980+43*(i+1))
print("PASS F04 convex integrand, SI dimensions, switch, source constants, percentage and grid brackets")

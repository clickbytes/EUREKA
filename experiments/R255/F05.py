"""R255 F05 checks: Potts map, long range, degenerate minimum, helium arithmetic."""
import sympy as sp
from mpmath import mp, mpf, log, exp, findroot, diff, sqrt

mp.dps = 40


def slope(q, guess):
    R = lambda K: 2*log((exp(2*K) + q - 1)/(2*exp(K) + q - 2))
    K = findroot(lambda K: R(K) - K, mpf(guess))
    assert K > mpf("0.5")
    return K, diff(R, K)


K2, l2 = slope(2, "1.2")
K3, l3 = slope(3, "1.4")
assert abs(l2 - mpf("1.6785735")) < mpf("1e-6")          # Ising value recovered
y2, y3 = log(l2)/log(2), log(l3)/log(2)
assert abs(K3 - log(4)) < mpf("1e-30") and abs(l3 - mpf(16)/9) < mpf("1e-30") and y3 - y2 > mpf("0.08")
assert (4**2 + 2)**2 == 4*(2*4 + 1)**2          # x = 4 is fixed at q = 3, exact

D, s = sp.symbols("D sigma", positive=True)
al, be, ga = (D - 2*s)/(D - s), sp.Rational(1, 2), s/(D - s)
de, nu, et = (D + s)/(D - s), 1/(D - s), 2 - s
for e in (al + 2*be + ga - 2, ga - be*(de - 1), ga - nu*(2 - et), 2 - al - D*nu):
    assert sp.simplify(e) == 0
assert sp.simplify(ga - 1/(D/s - 1)) == 0
assert ga.subs(s, 2) == 2/(D - 2)
assert ga.subs({D: 5, s: 4}) == 4 != 1
assert ga.subs({D: 3, s: sp.Rational(7, 4)}) != ga.subs({D: 3, s: 2})

# helium
ds, dds = mpf("1.51136"), mpf("0.00022")
nu_b = 1/(3 - ds)
a_b, da_b = 2 - 3*nu_b, 3*nu_b**2*dds
assert abs(nu_b - mpf("0.67175")) < mpf("1e-5")
assert abs(a_b + mpf("0.01526")) < mpf("1e-5") and abs(da_b - mpf("0.0003")) < mpf("1e-5")
n = abs(a_b - mpf("-0.0127"))/sqrt(da_b**2 + mpf("0.0003")**2)
assert 5.8 < n < 6.3
assert mpf("0.0012")/mpf("0.0019") < 1 < 4 < mpf("0.0022")/mpf("0.0005") < 5
print("ok F05 y3", mp.nstr(y3, 5), "sigmas", mp.nstr(n, 3))

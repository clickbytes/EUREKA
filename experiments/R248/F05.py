"""R248/F05: coefficients of the BGK model, long-time tail integral, quoted ratio."""
from sympy import Rational as R, exp, integrate, oo, pi, simplify, sqrt, symbols, log, limit

n, m, kT, tau, c = symbols("n m kT tau c", positive=True)
s2 = kT / m


def mom(p):  # one-dimensional Gaussian moment with variance kT/m
    cx = symbols("cx", real=True)
    return simplify(integrate(cx**p * exp(-cx**2 / (2 * s2)), (cx, -oo, oo)) / sqrt(2 * pi * s2))


M = {p: mom(p) for p in (0, 2, 4, 6)}
assert M[0] == 1 and simplify(M[4] - 3 * M[2] ** 2) == 0
p = n * kT
# shear: f1 = -tau f0 (m/kT) cx cy du; P_xy = m n <cx cy f1/f0>
eta = simplify(tau * m * n * (m / kT) * M[2] * M[2])
assert simplify(eta - p * tau) == 0
# heat: f1 = -tau f0 cx (m c^2/(2kT) - 5/2) dT/T; q_x = n <(m c^2/2) cx f1/f0>
c2cx2 = M[4] + 2 * M[2] * M[2]  # <c^2 cx^2>
c4cx2 = M[6] + 4 * M[4] * M[2] + 2 * M[4] * M[2] + 2 * M[2] ** 3  # <c^4 cx^2>
kappa_over_k = simplify(tau * n * (m / 2) * ((m / (2 * kT)) * c4cx2 - R(5, 2) * c2cx2) / kT)
assert simplify(kappa_over_k - R(5, 2) * p * tau / m) == 0
# Prandtl number cp eta / kappa with cp = 5 k / (2 m)
assert simplify((R(5, 2) / m) * eta / kappa_over_k) == 1
assert simplify((R(5, 2) / m) * eta / kappa_over_k) != R(2, 3)
# Green-Kubo tail t^(-d/2)
t, L = symbols("t L", positive=True)
assert limit(integrate(t**-1, (t, 1, L)), L, oo) == oo
assert integrate(t ** R(-3, 2), (t, 1, oo)) == 2
# quoted values of Soni et al. (arXiv v1), units 1e-8 Pa m s
eo, se, es, ses = R(14, 10), R(1, 10), R(49, 10), R(2, 10)
ratio = eo / es
err = ratio * sqrt((se / eo) ** 2 + (ses / es) ** 2)
assert ratio == R(2, 7) and R(22, 1000) < err < R(25, 1000)
print("PASS F05")

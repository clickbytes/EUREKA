"""Numbers quoted in session 48 and T02, from the bounds of R339 and R335."""
from math import cos, pi, sin

HUBBLE_GYR = 977.79 / 68.5  # 1/H0 for 68.5 km/s/Mpc


def size(m, eps):
    return 0.5159 * m / eps


def life(m, eps):
    return 0.912 * m * eps**-1.5 * HUBBLE_GYR


assert size(0.29, 0.0031) > 48 and size(0.315, 0.001) > 162
assert 21_000 < life(0.29, 0.0031) < 23_000
assert 125_000 < life(0.315, 0.001) < 135_000

# Flat or open space: a^3 R / 6 = d(a^2 a')/dt + a(k - a'^2). Closed dust, a = 1 - cos x, dt = a dx,
# gives 2 pi for the integral of a(k - a'^2) dt, k = 1. The integrand is negative when k <= 0.
n = 200000
total = 0.0
for i in range(n):
    x = 2 * pi * (i + 0.5) / n
    a = 1 - cos(x)
    v = sin(x) / a
    total += a * (1 - v * v) * a * (2 * pi / n)
assert abs(total - 2 * pi) < 1e-3, total
for k in (0.0, -1.0):
    assert all(a * (k - v * v) < 0 for a in (0.1, 1.0, 9.0) for v in (0.2, 1.0, 3.0))
# Negative control: closed space allows a positive integrand.
assert 1.0 * (1.0 - 0.2**2) > 0
# Deep-cut corollary, cuts at x_c = a_c/a_max <= 1/100 (interval arithmetic).
from mpmath import iv, mpf

iv.dps = 30
xc, k34 = iv.mpf(1) / 100, iv.mpf(3) / 4
# 0.99/x <= q <= 1/x on x <= x_c, for every 0 < kappa <= 3/4
assert (iv.mpf("0.01") / xc).a >= (k34 + xc**2).b
low = (iv.mpf(4) / 3 * (k34 * iv.sqrt(k34) / iv.sqrt(iv.mpf("0.99")) + iv.sqrt(k34)) * xc * iv.sqrt(xc))
assert low.b <= mpf("0.0021")
assert mpf("0.9128") - mpf("0.0021") >= mpf("0.910")  # K > 0.9128 (R339)
# kappa > 3/4: removed time <= (8/3) x_c^{3/2} a_max / sqrt(1.3 eps)
high = iv.mpf(8) / 3 / iv.sqrt(iv.mpf("1.3")) * xc * iv.sqrt(xc)
assert high.b <= mpf("0.00234")
assert mpf("1.68554") - mpf("0.00001") - mpf("0.00234") >= mpf("1.68")
assert mpf("1.68") * mpf("0.75") >= mpf("1.26")
print("PASS R340")

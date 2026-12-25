"""Spot checks of R492 (under a minute). Needs only joint.py and R486/quadratic_medium.py."""
from math import sqrt, exp, log, cos, sin, pi
import joint as j
from joint import V, c_min, passing, evo, share, qm

M1, M2 = qm.M_LOW, qm.M_HIGH

# 1. free limit of R454: C = 0.25, frozen 1 %, no induced mass
for c, lo, hi in ((2 / 7, 0.097, 0.764), (0.0, 0.208, 1.0)):
    v = V(c, induced=False)
    a, b = passing(M1, 0.25, 0.01, v)[0], passing(M2, 0.25, 0.01, v)[0]
    print("R454 c=%.3f: %.3f %.3f" % (c, a, b))
    assert abs(a - lo) < 0.004 and abs(b - hi) < 0.006


# 2. own integration (full RK4 to today, induced mass included) against the amplitude used
def own(m, K, h=0.002):
    """phi and dphi/dN today, frozen start at a = 1e-6."""
    mm = (m / j.HEV)**2

    def rhs(N, y, p):
        a = exp(N)
        e2 = 0.315 / a**3 + 9.1e-5 / a**4 + 1 - 0.315 - 9.1e-5
        dl = -(3 * 0.315 / a**3 + 4 * 9.1e-5 / a**4) / (2 * e2)
        return p, -(3 + dl) * p - (mm + 3 * K / a**3) / e2 * y

    N, y, p = log(1e-6), 1.0, 0.0
    while N < -1e-12:
        a = exp(N)
        e2 = 0.315 / a**3 + 9.1e-5 / a**4 + 0.685
        s = min(0.005, h * 30 / max(sqrt((mm + 3 * K / a**3) / e2), 1.0), -N)
        k1 = rhs(N, y, p)
        k2 = rhs(N + s / 2, y + s / 2 * k1[0], p + s / 2 * k1[1])
        k3 = rhs(N + s / 2, y + s / 2 * k2[0], p + s / 2 * k2[1])
        k4 = rhs(N + s, y + s * k3[0], p + s * k3[1])
        y += s / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += s / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        N += s
    return y, p


for m, c, C in ((M1, 2 / 7, 0.68), (2e-29, 0.0, 1.0)):
    K = V(c).K(C)
    y, p = own(m, K)
    w = sqrt((m / j.HEV)**2 + 3 * K)
    A2 = y * y + ((p + 1.5 * y) / w)**2
    print("amplitude^2 own/used at m=%.2g C=%.2f: %.4f" % (m, C, A2 / evo(m, K)[1]))
    assert abs(A2 / evo(m, K)[1] - 1) < 0.01

# 3. brute-force phase fraction (free fall and clocks) against passing()
v, m, C, dv = V(2 / 7), 2e-29, 0.78, 0.01
A2, w, n, hit = evo(m, v.K(C))[1], m / j.HEV * j.H0, 200000, 0
for i in range(n):
    th = pi * (i + 0.5) / n
    u = dv * A2 * cos(th)**2
    du = 2 * dv * A2 * cos(th) * (w * sin(th) + 1.5 * j.H0 * cos(th))
    hit += 2 * C * u <= j.N2 / (2 * (2 / 7 + 0.081)) and abs(du) <= j.CLOCK
print("brute %.5f, passing %.5f" % (hit / n, passing(m, C, dv, v)[0]))
assert abs(hit / n - passing(m, C, dv, v)[0]) < 2e-4

# 4. coupling to zero (no shift) passes everything
for c in (0.0, 2 / 7):
    for m in (1e-30, M1, M2, 1e-28):
        assert abs(passing(m, 0.25, 1e-9, V(c))[0] - 1) < 1e-9

# 5. monotonic in C: free field everywhere, with induced mass in the range C = 0.25 to 2 (c = 0).
#    It is NOT monotonic at large C with the induced mass (the field is then nearly gone at recombination).
for v in (V(0.0, induced=False), V(2 / 7, induced=False), V(0.0)):
    for m in (M1, 2e-29, M2):
        f = [passing(m, C, 0.01, v)[0] for C in (0.25, 0.5, 1.0, 2.0)]
        assert all(a >= b - 1e-9 for a, b in zip(f, f[1:])), f

# 6. least C saturates the share, and is monotonic in x_max
for c in (0.0, 2 / 7):
    cs = [c_min(M1, 0.01, x, V(c)) for x in j.XMAX]
    for x, C in zip(j.XMAX, cs):
        assert abs(share(M1, C, 0.01, V(c)) / x - 1) < 2e-4
    assert cs[1] > cs[0] > cs[2]

# 7. past scale factor against a direct age integral
ap, K = j.past(), 2000
h = (1 - ap) / K
f = lambda a: 1 / (a * j.H0 * sqrt(0.315 / a**3 + 9.1e-5 / a**4 + 0.685 - 9.1e-5))
dt = h / 3 * sum((1 if i in (0, K) else 4 if i % 2 else 2) * f(ap + i * h) for i in range(K + 1))
assert abs(dt / 1.8e9 - 1) < 1e-4
print("PASS R492")

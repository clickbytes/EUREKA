"""R495: independent recomputation for the review of R490, R491 and the revised proposals.

Pure Python. Paper values are typed in (see review.md for where each was read).
Integrates phi'' + 3H phi' + m^2 phi = 0 in cosmic time (R490 integrates in ln a).
"""
from math import sqrt, log, exp

H0 = 67.4 / 3.0856775814e19 * 6.582119569e-16          # eV
OM, OR = 0.315, 9.1e-5
OL = 1 - OM - OR
WM, WDM = OM * 0.674**2, 0.120
C0, DV = 0.25, 0.01


def hub(a):
    return sqrt(OR / a**4 + OM / a**3 + OL)


def run(m):
    """Return (share of all matter today at C=C0, u(z=1100)/u_ini)."""
    mu = m / H0
    a = 1e-6
    t, f, p = a * a / (2 * sqrt(OR)), 1.0, 0.0
    rec = None

    def d(a, f, p):
        h = hub(a)
        return a * h, p, -3 * h * p - mu * mu * f

    while a < 1:
        h = hub(a)
        dt = min(0.004 / h, 0.05 / mu)
        if a * (1 + h * dt) > 1:
            dt = (1 - a) / (a * h)
        k1 = d(a, f, p)
        k2 = d(a + dt / 2 * k1[0], f + dt / 2 * k1[1], p + dt / 2 * k1[2])
        k3 = d(a + dt / 2 * k2[0], f + dt / 2 * k2[1], p + dt / 2 * k2[2])
        k4 = d(a + dt * k3[0], f + dt * k3[1], p + dt * k3[2])
        a_new = a + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        f += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        p += dt / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        if rec is None and a_new >= 1 / 1101:
            rec = f * f
        if a_new >= 1 - 1e-12:
            break
        a = a_new
    omega = DV / (3 * C0) * (p * p + mu * mu * f * f)    # M reduced Planck mass
    return omega / OM, rec


def from_F(F):
    """Share of cold dark matter today -> share of all matter."""
    return F * WDM / WM


XMAX = {"BSW Planck+SDSS, 1e-30": from_F(0.0112), "BSW Planck+SDSS, 1e-29": from_F(0.0101),
        "BSW Planck only, 1e-30": from_F(0.0152), "BSW 2025 text, upper 2 %": from_F(0.02),
        "Hlozek 2015 data": 0.004 / WM}

res = {}
for m in (7.4e-30, 1e-29, 5e-29, 5.08e-29):
    x, rec = run(m)
    res[m] = (x, rec)
    print(f"m={m:.3g}  share at C=0.25: {100 * x:.2f} %   u(z=1100)/u_ini={rec:.3f}")
    for k, v in XMAX.items():
        print(f"      {k:28s} x_max={100 * v:.2f} %  least C={C0 * x / v:.2f}")

# R490 numbers reproduced
assert abs(res[7.4e-30][0] - 0.0335) < 0.0006 and abs(res[5.08e-29][0] - 0.0415) < 0.0008
assert abs(from_F(0.0101) - 0.0085) < 0.0001 and abs(from_F(0.0112) - 0.0094) < 0.0001
# C = 0.25 fails even the loosest per-mass values used here
assert all(res[m][0] > v for m in res for v in XMAX.values())
# the least C is not 1.0 to 1.2 for every data choice
assert C0 * res[7.4e-30][0] / XMAX["BSW Planck only, 1e-30"] < 0.7
# at the upper mass the field has already moved by z = 1100
assert res[5e-29][1] < 0.95 < res[7.4e-30][1]

# R491 helium arithmetic
YP0 = 0.2467
for S, lo, hi in ((-2.89, -0.23, 0.48), (-1.20, -0.56, 1.16)):
    c = 100 * (0.2458 / YP0 - 1) / S
    s = 100 * 0.0013 / YP0 / abs(S)
    assert abs(c - 1.96 * s - lo) < 0.02 and abs(c + 1.96 * s - hi) < 0.02
    print(f"He LBT S={S}: {c:+.2f} +- {s:.2f} %, 1 % is {(1 - c) / s:.1f} sigma")
# slope read from Feng Fig. 4
assert abs((0.2243 - 0.2528) / 0.04 / 0.2462 + 2.89) < 0.02
# ACT DR6 P-ACT-LBS: distance of +1 %
assert abs((1.0 - 0.63) / 0.56 - 0.66) < 0.01

# Twins Study dilation, 400 km, 7.7 km/s, 340 d
c_ = 299792458.0
kin = 7.7e3**2 / (2 * c_**2)
grav = 3.986e14 / c_**2 * (1 / 6.371e6 - 1 / 6.771e6)
net = (kin - grav) * 340 * 86400
print(f"Twins: kinematic {kin:.2e}, gravity {grav:.2e} (opposite sign), net {1000 * net:.1f} ms")
assert 0.008 < net < 0.009
# relaxation example
def step(x, k):
    return k + (x - k) * exp(-1)
assert abs(step(step(0, 1), 3) - step(step(0, 3), 1) - 2 * (1 - exp(-1))**2) < 1e-12
print("PASS R495")

"""R490: convert published 95 % limits on an ultralight field to a matter share x and a least C.

Input numbers are transcribed from the papers listed in NOTES.md; this file does not fetch them.
"""
from math import sqrt, log

H0_KM, OM, OR = 67.4, 0.315, 9.1e-5
h = H0_KM / 100
OL = 1 - OM - OR
WM = OM * h * h                      # physical density of all matter, about 0.1431
WDM = 0.120
H0_EV = H0_KM / 3.0856775814e19 * 6.582119569e-16
MASSES = [7.4e-30, 1e-29, 2e-29, 3e-29, 5.08e-29]
DV, C0 = 0.01, 0.25


def omega_phi(m, u=DV, C=C0):
    """Density share today of a free field frozen at u = C phi^2/(2 M^2)."""
    mu = m / H0_EV

    def rhs(N, f, p):                # f = phi/phi_ini, p = df/dN
        e3, e4 = OM * 2.718281828459045 ** (-3 * N), OR * 2.718281828459045 ** (-4 * N)
        E2 = e3 + e4 + OL
        dlnH = -(3 * e3 + 4 * e4) / (2 * E2)
        return p, -(3 + dlnH) * p - mu * mu / E2 * f, E2

    N, f, p = log(1e-6), 1.0, 0.0
    while N < 0:
        E2 = rhs(N, f, p)[2]
        d = min(0.005, 0.06 * sqrt(E2) / mu, -N)
        k1 = rhs(N, f, p)
        k2 = rhs(N + d / 2, f + d / 2 * k1[0], p + d / 2 * k1[1])
        k3 = rhs(N + d / 2, f + d / 2 * k2[0], p + d / 2 * k2[1])
        k4 = rhs(N + d, f + d * k3[0], p + d * k3[1])
        f += d / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += d / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        N += d
    E0 = OM + OR + OL
    return u / (3 * C) * (E0 * p * p + mu * mu * f * f)


# Published 95 % limits at (1e-30, 1e-29) eV, converted to share of all matter.
def of_wh2(a, b):
    return (a / WM, b / WM)


def of_cdm(a, b):
    return (a * WDM / WM, b * WDM / WM)


SETS = {
    # coupled field (electron mass varies): Baryakhtar et al., Planck 2018 + SDSS BAO
    "coupled_planck_sdss": of_cdm(0.0112, 0.0101),
    # uncoupled field
    "planck2018": of_wh2(0.00145, 0.00136),
    "planck2018_boss": of_wh2(0.00099, 0.00097),
    "planck_desi_dr1": of_wh2(0.00044, 0.00038),
    "planck_act_desi_dr1": of_wh2(0.00045, 0.00047),
}


def x_limit(m, name="coupled_planck_sdss"):
    """Linear in log m between 1e-30 and 1e-29 eV; held constant above 1e-29 eV (extrapolation)."""
    lo, hi = SETS[name]
    t = min(max(log(m / 1e-30) / log(10), 0.0), 1.0)
    return lo + t * (hi - lo)


om = {m: omega_phi(m) for m in MASSES}
# agreement with the densities computed in R454 (C = 0.25)
for m, ref in zip(MASSES, [0.0105, 0.0108, 0.0115, 0.0121, 0.0131]):
    assert abs(om[m] / ref - 1) < 0.02, (m, om[m], ref)

print("m [eV]     x(C=.25) Omega_phi  x_max   least C (dv=1%)  largest dv at C=.25 | least C per data set")
for m in MASSES:
    x = om[m] / OM
    xm = x_limit(m)
    others = " ".join(f"{C0 * x / x_limit(m, n):.2f}" for n in SETS)
    print(f"{m:8.3g}  {x:.4f}   {om[m]:.4f}   {xm:.4f}  {C0 * x / xm:.2f}             {DV * xm / x:.4f}            | {others}")
    for n in SETS:
        assert x_limit(m, n) < x, (n, m)        # C = 0.25 fails every set
    assert 0.9 < C0 * x / xm < 1.3

# control: the old 3 % reproduces C close to 0.25 to 0.35
assert 0.25 < C0 * om[MASSES[0]] / OM / 0.03 < 0.30
assert 0.0026 < x_limit(1e-29, "planck_desi_dr1") < 0.0028   # the paper quotes 0.27 %
print("data sets:", ", ".join(SETS))
print("PASS R490")

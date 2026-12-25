"""R448: ceiling on d ln(v/Lambda)/dt from free fall and the expansion. Numbers only, no simulation."""
from math import sqrt, isclose

H0 = 7.16e-11            # per year (H0 = 70 km/s/Mpc)
N2, N5 = 2.5e-12, 1.04e-16
OD = 0.7
F, FS = 0.048, 0.093     # Earth's v-fraction, without / with strange quark


def beta(c, f=F, n2=N2):             # n2 = |du/dPhi| = 2 beta alpha_E, alpha_E = (c+f) beta
    return sqrt(n2 / (2 * abs(c + f)))


def C(c, f=F, n2=N2):                # x <= C sqrt(Omega (1+w))
    return beta(c, f, n2) * H0 * sqrt(3)


def Cp(c, f=F):                      # x <= Cp sqrt(1+w0), Omega = 0.7
    return C(c, f) * sqrt(OD)


def near(a, b, tol=6e-3):
    assert isclose(a, b, rel_tol=tol), (a, b)


PORTAL, MINIMAL, GLUON = 2 / 7, 0.0, -1.0

# matching to R348 (d per kappa phi, kappa^2 = 4 pi G) and R434 (delta sin theta)
K = 2 / 9 + 7 / 9 * F
near(K, 7 / 9 * (2 / 7 + F), 1e-12)
d = sqrt(N2 / (7 / 9 * K))
near(d, 3.52e-6)
near(7 / 9 * d / sqrt(2), beta(PORTAL), 1e-9)             # beta = (7/9) d / sqrt2
near(sqrt(2) * d, 4.97e-6)                                # delta sin(theta) = sqrt2 d
near(7 / 9 * 4.93e-6 / 2 * H0 * sqrt(3 * OD), 1.99e-16)   # R434 coefficient

# coupling ceilings and constants
for c, f, b, cc, cp in [(PORTAL, F, 1.935e-6, 2.40e-16, 2.01e-16),
                        (PORTAL, FS, 1.817e-6, 2.25e-16, 1.89e-16),
                        (MINIMAL, F, 5.10e-6, 6.33e-16, 5.29e-16),
                        (MINIMAL, FS, 3.67e-6, 4.55e-16, 3.80e-16),
                        (GLUON, F, 1.146e-6, 1.42e-16, 1.19e-16)]:
    near(beta(c, f), b); near(C(c, f), cc); near(Cp(c, f), cp)
near(Cp(PORTAL) * sqrt(2.47e-12 / N2), 1.995e-16)         # recomputed N2

# drift table, Omega = 0.7
table = {PORTAL: (2.01e-17, 6.35e-17, 1.10e-16),
         MINIMAL: (5.29e-17, 1.67e-16, 2.90e-16),
         GLUON: (1.19e-17, 3.76e-17, 6.51e-17)}
for c, row in table.items():
    for w, val in zip((0.01, 0.1, 0.3), row):
        near(Cp(c) * sqrt(w), val)
# 1+w0 below which the ceiling is already under the clock bound
near((N5 / Cp(PORTAL)) ** 2, 0.269)
near((N5 / Cp(MINIMAL)) ** 2, 0.0386)
near((N5 / Cp(GLUON)) ** 2, 0.765)
# matter-like field, Omega_phi = 0.03, 1+w <= 2
near(C(PORTAL) * sqrt(0.06), 5.88e-17)
near(C(MINIMAL) * sqrt(0.06), 1.55e-16)
# field carrying all of rho+p (matter included), q0 = -0.55
near(beta(PORTAL) * H0 * sqrt(2 * 0.45), 1.31e-16)
# clock sensitivity needed at 1+w0 = 0.05
near(Cp(PORTAL) * sqrt(0.05), 4.49e-17)
near(Cp(MINIMAL) * sqrt(0.05), 1.18e-16)
near(Cp(GLUON) * sqrt(0.05), 2.66e-17)
# reverse reading
for c, row in {PORTAL: (0.248, 2.48e-3, 1.20e-4),
               MINIMAL: (0.0357, 3.57e-4, 1.73e-5),
               GLUON: (0.707, 7.07e-3, 3.42e-4)}.items():
    for x, val in zip((1e-16, 1e-17, 2.2e-18), row):
        near((x / Cp(c)) ** 2, val)
for x, val in zip((1e-16, 1e-17, 2.2e-18), (0.174, 1.74e-3, 8.41e-5)):
    near((x / C(PORTAL)) ** 2, val)
# clock test in a potential (N3, 1.0e-6): coupling limit and ratio to free fall
near(beta(PORTAL, n2=1.0e-6), 1.22e-3)
near(beta(PORTAL, n2=1.0e-6) / beta(PORTAL), 632)
# range: hbar c / Earth radius, eV
near(1.973e-7 / 6.371e6, 3.10e-14)
# pure kinetic field: Omega0 allowed by an extra BBN fraction < 0.05
a_bbn, Or = 3e-10, 9e-5
assert 0.05 * Or * a_bbn ** 2 < 1e-24

print("PASS R448")

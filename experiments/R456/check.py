"""R456: recomputations for the review of R450 and R452. Numbers only."""
from math import sqrt, isclose

def near(a, b, tol=0.01):
    assert isclose(a, b, rel_tol=tol), (a, b)

# --- B: linear rows of R452 (H0 = 70, f_E = 0.081) ---
H0, N2, N5, Om, FE = 7.16e-11, 2.5e-12, 1.04e-16, 0.7, 0.081
C = lambda c: H0 * sqrt(3 * N2 / (2 * abs(c + FE)))
for c, val, thr in [(2/7, 2.29e-16, 0.295), (0, 4.87e-16, 0.065), (-1, 1.45e-16, 0.735)]:
    near(C(c), val); near((N5 / C(c))**2 / Om, thr)
near(C(2/7) * sqrt(Om * 0.1), 6.07e-17); near(C(2/7) * sqrt(Om * 0.01), 1.92e-17)
near(C(0) * sqrt(Om * 0.1), 1.29e-16)          # above N5: detection near N5 allowed
near(4e-9 / 1.8e9, 2.22e-18)

# --- B: quadratic row. R449 window and onset, H0 = 67.4, C = 0.25 ---
h = 67.4 / 977.8e9
EV = 6.582119569e-16 / 3.15576e7
n5 = (3.1 + 2 * 3.4) * 1e-17 / (1 - 0.048 + 0.002)

def u_peak(mev):
    lo, hi = 0.0, 1e8
    for _ in range(200):
        z = (lo + hi) / 2
        H = h * sqrt(0.315 * (1 + z)**3 + 9.1e-5 * (1 + z)**4)
        lo, hi = (z, hi) if H < mev / EV / 1.5 else (lo, z)
    return 1e-2 / (1 + z)**3

def lower_edge():
    lo, hi = 1e-31, 5e-29
    for _ in range(200):
        m = sqrt(lo * hi)
        lo, hi = (m, hi) if m / EV * u_peak(m) > n5 else (lo, m)
    return m

masses = [lower_edge(), 1e-29, 3e-29, 5.08e-29]

def allowed(beta):
    out = []
    for m in masses:
        up = u_peak(m)
        drift = m / EV * up / n5
        r = sqrt(2 * 0.25 * up) / beta
        out.append(drift if r <= sqrt(2) else drift * 2 / r * sqrt(1 - 1 / r**2))
    return out

beta = lambda c, fE: sqrt(N2 / (2 * abs(c + fE)))
rows = {}
for name, c in [("portal", 2/7), ("v alone", 0.0), ("gluon", -1.0)]:
    old = 7 * 3.5e-6 / (9 * sqrt(2)) if c > 0 else beta(c, 0.048)
    a, b = allowed(old), allowed(beta(c, FE))
    rows[name] = (max(a), max(b))
    print(name, "f_E=0.048:", [round(x, 2) for x in a], " f_E=0.081:", [round(x, 2) for x in b])
near(rows["portal"][0], 0.31, 0.03); near(rows["v alone"][0], 0.77, 0.02)   # as printed
near(rows["portal"][1], 0.30, 0.02); near(rows["v alone"][1], 0.61, 0.02)   # consistent f_E
for c in (2/7, 0.0):
    ceil = beta(c, FE) * h * sqrt(6 * 0.03)
    print(f"linear oscillating, Omega=0.03, c={c:.3f}: {ceil:.2e}/yr = {ceil/n5:.2f} N5")

# --- A: published Higgs-only number (0809.4628, Scenario 3) ---
near(9.5e-6 * 3.5e-11, 3.3e-16)                # beta_H x phidot_max
near((2/9) / (7/9), 2/7, 1e-12)                # eq. (40), d_H = 1: the portal c
near(3.3e-16 * 7/9, 2.57e-16)
near(C(2/7) * sqrt(0.73 * 0.1), 6.2e-17)
near(2.57e-16 / 6.2e-17, 4.15, 0.02)
near(3.5e-6 * sqrt(1 - 0.4 - 0.45) * 66 * 1.0227e-12, 0.9e-16, 0.03)  # DPV eq. (18)
print("PASS R456")

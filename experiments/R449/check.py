#!/usr/bin/env python3
"""R449: ceiling on du/dt for quadratic coupling and for an oscillating field. u = ln(v/Lambda_QCD)."""
from math import sqrt, sin, cos, pi, asin, isclose

# inputs (STO core_numbers.py conventions; free fall as in R348/R432)
H0 = 67.4 / 977.8e9                 # 1/yr
OM, OR, ZREC = 0.315, 9.1e-5, 1100.0
N5 = (3.1 + 2 * 3.4) * 1e-17 / (1 - 0.048 + 0.002)   # 1/yr
EV = 6.582119569e-16 / 3.15576e7    # eV per (1/yr)
N2 = 2.5e-12                        # |du/dPhi|
D_MAX = 3.5e-6                      # R348, d ln v/d(kappa phi), kappa^2 = 4 pi G
BETA = 7 * D_MAX / (9 * sqrt(2))    # du/d(phi/M), M reduced Planck mass
F_E = N2 / (2 * BETA**2)            # d ln m_Earth / du, from du/dPhi = 2 f_E beta^2
XI, DV, XMAX, CMIN = 1.5, 1e-2, 0.03, None
CMIN = XI**2 * DV / (3 * XMAX)
OPHI = XMAX * OM
assert isclose(CMIN, 0.25) and 0.32 < F_E < 0.35 and isclose(BETA, 1.925e-6, rel_tol=1e-3)
assert isclose(BETA, 7 / 18 * 4.93e-6, rel_tol=5e-3)          # same as R432/R434 delta sin(theta)

# identities: quadratic coupling, phi = A cos(mt)
for C, A, m, t in [(0.25, 0.3, 2.0, 0.37), (3.0, 1e-3, 5.0, 1.9)]:
    u = lambda s: C * (A * cos(m * s))**2 / 2
    ubar = C * A**2 / 4
    h = 1e-6
    assert isclose(u(t), ubar * (1 + cos(2 * m * t)), rel_tol=1e-12)
    d = (u(t + h) - u(t - h)) / (2 * h)
    assert isclose(d, -2 * m * ubar * sin(2 * m * t), rel_tol=1e-6)
    beta_eff = C * A * cos(m * t)
    assert isclose(beta_eff**2, 2 * C * u(t), rel_tol=1e-12)
    assert isclose(d**2, 4 * m**2 * u(t) * (2 * ubar - u(t)), rel_tol=1e-6)

def ceiling(ophi):                  # 1/yr ; independent of m and C
    return BETA * H0 * sqrt(6 * ophi)

def m_yr(mev): return mev / EV
def H(z): return H0 * sqrt(OM * (1 + z)**3 + OR * (1 + z)**4)

def onset(mev):
    lo, hi = 0.0, 1e8
    for _ in range(200):
        z = 0.5 * (lo + hi)
        lo, hi = (z, hi) if H(z) < m_yr(mev) / XI else (lo, z)
    return z

def u_peak(mev):                    # peak u today, envelope a^-3 after onset (STO switch convention)
    return DV / (1 + onset(mev))**3

m_hi = XI * H(ZREC) * EV
lo, hi = 1e-31, m_hi
for _ in range(200):
    mid = sqrt(lo * hi)
    lo, hi = (mid, hi) if m_yr(mid) * u_peak(mid) > N5 else (lo, mid)
m_lo = sqrt(lo * hi)
assert isclose(m_lo, 7.4e-30, rel_tol=0.02) and isclose(m_hi, 5.1e-29, rel_tol=0.02)

print(f"N5={N5:.4g}/yr  beta_max={BETA:.3g}  f_E={F_E:.3f}  C_min={CMIN}  H0={H0*EV:.3g} eV")
print("m[eV]  m/H0  T_u[yr]  u_peak  drift  drift/N5  drift_matter/N5  beta_amp/beta_max  (rms)  du/dPhi_peak/N2  maxdrift_after_FF/N5")
rows = {}
for mev in [m_lo, 1e-29, 3e-29, m_hi]:
    up = u_peak(mev); w = m_yr(mev)
    drift = w * up                          # 2 m ubar, ubar = up/2
    drift_md = OM * H0**2 * XI**2 * DV / w  # pure matter formula
    r = sqrt(2 * CMIN * up) / BETA          # beta_amp / beta_max
    # max |du/dt| over phases with |beta_eff| <= beta_max
    if r > sqrt(2):
        allowed = drift * 2 * (1 / r) * sqrt(1 - 1 / r**2)
    else:
        allowed = drift
    print(f"{mev:.2e} {w/(H0):7.0f} {pi/w:.2e} {up:.2e} {drift:.2e} {drift/N5:.3f} {drift_md/N5:.3f} "
          f"{r:.2f} {r/sqrt(2):.2f} {4*F_E*CMIN*up/N2:.2f} {allowed/N5:.3f}")
    rows[mev] = (drift / N5, r, allowed)
assert isclose(rows[m_lo][0], 1, rel_tol=1e-3) and isclose(rows[m_hi][0], 0.18, abs_tol=0.005)
assert 6 < rows[m_lo][1] < 6.5 and 0.95 < rows[m_hi][1] < 1.05
# the ceiling identity: CMIN*A/M = beta_amp, phidot/M = sqrt(6 Ophi) H0, with Ophi read from the envelope
ophi_env = lambda mev: m_yr(mev)**2 * u_peak(mev) / (3 * CMIN * H0**2)
for mev, (_, r, a) in rows.items():
    assert a <= ceiling(ophi_env(mev)) * (1 + 1e-9)
r_lo = rows[m_lo][1]
assert isclose(rows[m_lo][2], ceiling(ophi_env(m_lo)) * sqrt(1 - 1 / r_lo**2), rel_tol=1e-9)
print(f"Omega_phi from envelope: m_lo {ophi_env(m_lo):.4f}, m_hi {ophi_env(m_hi):.4f}; nominal {OPHI:.4f}")
phase_fraction = 2 / pi * asin(1 / r_lo)
r_hi = rows[m_hi][1]
print(f"free-fall-allowed phase fraction at m_lo: {phase_fraction:.3f}; beta_amp/beta_max at the upper edge {r_hi:.3f}")

print("Omega_phi  ceiling[1/yr]  /N5")
for o in [0.03, OPHI, 1e-3]:
    print(f"{o:.4g} {ceiling(o):.3g} {ceiling(o)/N5:.3f}")
omega_cross = (N5 / (BETA * H0))**2 / 6
print(f"ceiling = N5 at Omega_phi = {omega_cross:.3f}")
assert ceiling(0.03) < N5 and 0.10 < omega_cross < 0.11

print("linear: m[eV]  T[yr]  amp today  amp z=0.14  amp z=2  (Omega_phi=0.03)")
amp = lambda mev, o=0.03: BETA * sqrt(6 * o) * H0 / m_yr(mev)
for mev in [1e-30, 1e-27, 1e-24]:
    a = amp(mev)
    print(f"{mev:.0e} {2*pi/m_yr(mev):.2e} {a:.2e} {a*1.14**1.5:.2e} {a*3**1.5:.2e}")
    assert a * (1 + 1.14**1.5) < 4e-9
m_oklo = BETA * sqrt(0.18) * H0 * (1 + 1.14**1.5) / 4e-9 * EV
u_frozen = BETA * sqrt(6 * 0.03 / OM) / XI
print(f"Oklo cannot bite above m = {m_oklo:.2e} eV; frozen value if onset in matter era = {u_frozen:.2e}")
assert 5e-31 < m_oklo < 8e-31 and u_frozen < 2.3e-6
print(f"period = 10 yr at m = {2*pi/10*EV:.2e} eV; screening C ~ {1/(2*F_E*7e-10):.1e}")
print("PASS R449")

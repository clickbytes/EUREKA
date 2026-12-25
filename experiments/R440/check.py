"""R440: reach of a clock comparison for a steady drift r of v/Lambda (2 sigma unless said)."""
from math import sqrt, isclose

YEAR_PER_DAY = 365.25
KQ = [1.5e5, 1.19e4, 1e3, 1e2]                  # |K_q| cases
SIG = [1e-12, 1.1e-13, 1e-15, 1e-18, 1e-19]     # per-point fractional uncertainty
R = [1.04e-16, 1e-17, 4e-18, 2.2e-18]           # target |r| per year
KMU = (1 - 0.048) + 0.002                       # E3/Cs: mu part plus kappa_q(Cs)
ALPHA2 = 2.4e-19 + 2 * 2.7e-19                  # |mean|+2 sigma, 1/yr
KALPHA = 5900.0


def keff(kq):
    """Th/optical: f_Th/Lambda ~ X_q^Kq, f_opt/Lambda ~ m_e/Lambda; sign of Kq negative."""
    return kq + 1


def slope_factor(n):
    return sqrt(12 * (n - 1) / (n * (n + 1)))


def t_need(sig, k, r, n=2):
    return 2 * sig * slope_factor(n) / (r * k)


# least-squares factor against a direct fit of n equally spaced points over unit span
for n in (2, 3, 5, 20, 101):
    x = [i / (n - 1) for i in range(n)]
    m = sum(x) / n
    assert isclose(1 / sqrt(sum((a - m) ** 2 for a in x)), slope_factor(n))
assert isclose(slope_factor(2), sqrt(2))

# clock limit and Oklo rate
assert isclose((3.1e-17 + 2 * 3.4e-17) / KMU, 1.04e-16, rel_tol=0.005)
assert isclose(4e-9 / 1.8e9, 2.2e-18, rel_tol=0.02)
assert isclose(2020407384335e3 * 1e-12, 2020.4, rel_tol=0.001)   # 2 kHz = 1e-12
assert isclose(220 / 2.0204073e15, 1.1e-13, rel_tol=0.02)

# table
print("T in years, 2 points, 2 sigma")
for k in KQ:
    for s in SIG:
        print(f"|Kq|={k:8.3g} sig={s:7.1e} " + " ".join(f"{t_need(s, keff(k), r):9.3g}" for r in R))
assert isclose(t_need(1.1e-13, keff(1.19e4), 2.2e-18), 11.9, rel_tol=0.01)
assert isclose(t_need(1.1e-13, keff(1.19e4), 1.04e-16), 0.251, rel_tol=0.01)
assert isclose(t_need(1e-12, keff(1.19e4), 2.2e-18), 108, rel_tol=0.01)
assert isclose(t_need(1e-15, keff(1e3), 2.2e-18), 1.28, rel_tol=0.01)

# sensitivity needed to pass Oklo in 10 yr
for s, want in ((1.1e-13, 1.41e4), (1e-15, 129.0)):
    assert isclose(2 * sqrt(2) * s / (2.2e-18 * 10), want, rel_tol=0.01)

# alpha leakage into r
for k, want in ((1.19e4, 3.9e-19), (1e3, 4.6e-18), (1e2, 4.6e-17)):
    assert isclose(KALPHA * ALPHA2 / k, want, rel_tol=0.02)
assert isclose(ALPHA2 / 2.2e-18, 0.354, rel_tol=0.01)   # need |Kq/K_alpha| above this

# atomic clocks
need_sigma_rate = KMU * 2.2e-18 / 2
assert isclose(need_sigma_rate, 1.05e-18, rel_tol=0.01)
assert isclose(3.4e-17 / need_sigma_rate, 32, rel_tol=0.02)
assert isclose(t_need(1e-16, KMU, 2.2e-18), 135, rel_tol=0.01)
assert isclose(t_need(1e-18, 0.48, 2.2e-18), 2.7, rel_tol=0.02)   # molecular vibration
assert isclose(t_need(4.6e-14, 0.48, 1.04e-16), 2606, rel_tol=0.01)

# thorium data in hand (illustrations, not limits)
slope2 = (2e-14 + 2 * 4e-14) * YEAR_PER_DAY / 1.19e4
assert isclose(slope2, 3.07e-15, rel_tol=0.01)
jila = 2 * sqrt(2) * 1.1e-13 / (7 / 12) / keff(1.19e4)
assert isclose(jila, 4.5e-17, rel_tol=0.01)

# Flambaum 2006 eq. (9) with X_q = X_s, rescaled from 3.5 to 8.356 eV
assert isclose(1e5 * 3.5 / 8.356, 4.19e4, rel_tol=0.01)
assert isclose(1e5 * (1 - 10) * 3.5 / 8.356, -3.77e5, rel_tol=0.01)
print("PASS R440")

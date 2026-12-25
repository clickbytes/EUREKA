"""R443 arithmetic: inputs are numbers printed in the papers cited in NOTES.md."""
from math import sqrt

SIGMA, R, F = 1.1e-13, 2.2e-18, 8.356  # reproducibility, rate per year, transition eV


def years(k):
    """Two points, 2 sigma: T = 2 sqrt(2) sigma / (r |K|)."""
    return 2 * sqrt(2) * SIGMA / (R * abs(k))


def kq_from_kalpha(ka, ks=-1.45):
    """f = dE_C + E_S and dE_S/E_S = ks dXq/Xq give Kq = ks (1 - Ka)."""
    return ks * (1 - ka)


assert abs(kq_from_kalpha(-0.82e4) + 1.19e4) < 50
assert abs(kq_from_kalpha(5900) - 8554) < 1
assert abs(kq_from_kalpha(5900 - 2300) - 5219) < 2
assert abs(kq_from_kalpha(5900 + 2300) - 11888) < 2

# Flambaum-Mansour eq. (35) uses Ka, not Ka - 1
assert abs(1.5 * 0.59e4 - 8850) < 1
# d ln E/d ln Lambda + d ln E/d ln mq must equal 1 if no other mass scale enters
assert abs((2.45) + (-1.45) - 1) < 1e-12
assert abs((7.9 - 1.5) - 6.4) < 1e-12

# Flambaum-Wiringa eqs. (1), (2), (6) from their own inputs (MeV)
e_so = 1.22 * -0.85
e_b = -e_so
d_omega = e_so * -0.22 + e_b * -1.45
assert -1.30 < d_omega < -1.25          # the paper prints +1.2
assert abs(1.5e5 * 7.6 / F - 1.364e5) < 100

# Flambaum 2006 eq. (9), rescaled from 3.5 eV
q06 = 1e5 * 3.5 / F
assert abs(q06 - 4.19e4) < 100 and abs(-10 * q06 + 4.19e5) < 1e3

rows = [("Flambaum-Mansour 0.89e4", 0.885e4), ("Fadeev 1.19e4", 1.19e4),
        ("Flambaum 2006 rescaled", q06), ("FW rescaled 1.36e5", 1.36e5),
        ("FW printed 1.5e5", 1.5e5), ("1e3", 1e3), ("1", 1.0)]
for name, k in rows:
    print(f"{name:28s} T = {years(k):.3g} yr")
assert 15.9 < years(0.885e4) < 16.1
assert 11.8 < years(1.19e4) < 12.0
assert 0.93 < years(1.5e5) < 0.95
assert 16.4 < years(kq_from_kalpha(5900)) < 16.7
print("PASS R443")

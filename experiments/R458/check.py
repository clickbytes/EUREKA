"""R458: arithmetic of the strange quark's share. Inputs are published numbers."""
from math import hypot

M_N = 938.919  # MeV, isospin average

# (sigma_piN, error, sigma_s, error) in MeV
SIGMA = {
    "FLAG24 2+1": (42.2, 2.4, 44.9, 6.4),
    "FLAG24 2+1+1": (60.9, 6.5, 41.0, 8.8),
    "Mainz 23": (43.7, 3.6, 28.6, 9.3),
}


def share(row):
    a, da, s, ds = row  # errors taken as independent
    return (a + s) / M_N, hypot(da, ds) / M_N


def n5(fp):
    """Repository formula (R444): 2 sigma clock drift of v/Lambda, per year."""
    return (3.1 + 2 * 3.4) * 1e-17 / (1 - fp + 0.002)


def close(got, want, tol, label):
    assert abs(got - want) <= tol, (label, got, want)


close(45 / M_N, 0.048, 0.0005, "u,d only")
for name, row in SIGMA.items():
    f, df = share(row)
    print(f"{name:14s} f_p={f:.4f}+-{df:.4f}  N5={n5(f):.3e} "
          f"[{n5(f - df):.3e}, {n5(f + df):.3e}]")

lo, dlo = share(SIGMA["FLAG24 2+1"])
hi, dhi = share(SIGMA["FLAG24 2+1+1"])
close(lo, 0.093, 0.0005, "low")
close(hi, 0.109, 0.0005, "high")
close(lo - dlo, 0.085, 0.001, "low - 1 sigma")
close(hi + dhi, 0.120, 0.001, "high + 1 sigma")
close(share(SIGMA["Mainz 23"])[0], 0.077, 0.0005, "Mainz")
close(n5(0.048), 1.038e-16, 5e-20, "N5 u,d")
close(n5(lo), 1.089e-16, 5e-20, "N5 low")
close(n5(hi), 1.108e-16, 5e-20, "N5 high")
close(n5(lo - dlo), 1.080e-16, 5e-20, "N5 low env")
close(n5(hi + dhi), 1.123e-16, 5e-20, "N5 high env")

# Other sigma_piN determinations, each with the FLAG 2+1 sigma_s
for name, piN in [("BMW 20", 0.0398 * M_N), ("RQCD 23", 43.9),
                  ("pheno, lattice convention", 59.0 - 3.1)]:
    f = (piN + 44.9) / M_N
    print(f"{name}: sigma_piN={piN:.1f} f_p={f:.4f} N5={n5(f):.3e}")
close(0.0577 * M_N, 54.2, 0.1, "BMW sigma_s")

# Heavy quarks: inside Lambda_3. Anomaly estimate of their share of m_N.
heavy = 3 * (2 / 27) * (1 - lo)
close(heavy, 0.0734 + 0.0702 + 0.0680, 0.012, "heavy share vs BMW")

# B: Walecka form used in print, a = V0 (cs K_sigma - cw K_omega - K_N), MeV
V0 = 50


def a_s(ks, kw, kn, cs=8.6, cw=6.6):
    return V0 * (cs * ks - cw * kw - kn)


close(a_s(0.54, 0.15, 0.19), 170, 5, "Flambaum-Shuryak 2003")
close(a_s(0.33, 0.045, 0.056), 120, 5, "Flambaum, Munro-Laylim 2022")
for ks in (0.01, -0.01):  # arXiv:1301.1738 prints both signs
    for cs, cw in ((7.5, 5.5), (8.6, 6.6)):
        a = a_s(ks, 0.02, 44.9 / M_N, cs, cw)
        err = V0 * hypot(cs * 0.05, cw * 0.04)
        print(f"K_sigma_s={ks:+.2f} ({cs},{cw}): a_s={a:.1f}+-{err:.1f} MeV")
        assert abs(a) < err

print("PASS R458")

"""R464: independent recomputation for the review of R458. Inputs are published numbers."""
from math import hypot

M_N = 938.919  # MeV


def close(got, want, tol, label):
    assert abs(got - want) <= tol, (label, got, want)


def n5(fp):
    return (3.1 + 2 * 3.4) * 1e-17 / (1 - fp + 0.002)


# FLAG 2024, Eqs. (444)-(447): (sigma_piN, err, sigma_s, err)
for name, (p, dp, s, ds), share, fp in [
    ("2+1", (42.2, 2.4, 44.9, 6.4), 0.048, 0.093),
    ("2+1+1", (60.9, 6.5, 41.0, 8.8), 0.044, 0.109),
]:
    f = (p + s) / M_N
    close(s / M_N, share, 5e-4, "strange share")
    close(f, fp, 5e-4, "f_p")
    print(f"FLAG {name}: s={s/M_N:.4f}({ds/M_N:.4f}) ud={p/M_N:.4f} "
          f"f_p={f:.4f}+-{hypot(dp, ds)/M_N:.4f} N5={n5(f):.4e}")
close((60.9 - 42.2) / hypot(6.5, 2.4), 2.7, 0.05, "tension")
close(n5(0.048), 1.038e-16, 5e-20, "STO core_numbers value")

# "BMW 20" row of R458 mixes in FLAG sigma_s; BMW's own fractions differ
mixed = (0.0398 * M_N + 44.9) / M_N
own = 0.0398 + 0.0577
close(mixed, 0.088, 5e-4, "R458 row")
close(own, 0.0975, 1e-6, "BMW own")
print(f"BMW: R458 row f_p={mixed:.4f} N5={n5(mixed):.4e}; own f_p={own:.4f} N5={n5(own):.4e}")

# Strange shares of other entries in FLAG Tables 71, 72 (central values, MeV)
for name, s in [("JLQCD 18", 17), ("MILC 09D", 59), ("BMW 11A", 67), ("BMW 15", 105)]:
    print(f"{name}: sigma_s/m_N={s/M_N:.3f}")
assert 105 / M_N > 0.058

# Heavy quarks in Lambda_3: d ln(m_e/m_N)/d ln v
F = 0.093
close(1 - (F + (1 - F) * 2 / 9), (1 - F) * 7 / 9, 1e-12, "u convention")


# Walecka form, MeV
def a_s(ks, kw, kn, cs=8.6, cw=6.6):
    return 50 * (cs * ks - cw * kw - kn)


close(a_s(0.54, 0.15, 0.19), 173, 1, "0212403")
close(a_s(0.33, 0.045, 0.056), 124, 1, "2211.03325")
for ks in (0.01, -0.01):
    for cs, cw in ((7.5, 5.5), (8.6, 6.6)):
        a = a_s(ks, 0.02, 44.9 / M_N, cs, cw)
        e = 50 * hypot(cs * 0.05, cw * 0.04)
        print(f"K_s={ks:+.2f} ({cs},{cw}): {a:.1f}+-{e:.1f}")
# Dmitriev-Flambaum -10: nucleon mass response 1/5 only
close(-0.05 * 0.2 * M_N, -9.4, 0.1, "0209409 Eq. 15")

# Oklo: |u| = 20 meV / |a_ud + a_s|
for tot in (180, 12, 2, 1.6, 1):
    print(f"total {tot} MeV: |u|<{0.020/(tot*1e6):.2e}")
close(0.020 / 180e6, 1.1e-10, 2e-12, "lower end")
close(0.020 / 2e6, 1e-8, 1e-15, "upper end means 2 MeV")
# total below which Oklo is weaker than clocks
t = 0.020 / (1.09e-16 * 1.8e9) / 1e6
print(f"Oklo weaker than clocks if |total| < {t:.2f} MeV (20 meV)")
close(t, 0.10, 0.005, "crossover")
for u in (1e-10, 4e-9, 1e-8):
    print(f"u={u:.0e}: clock/Oklo={1.04e-16/(u/1.8e9):.0f}")

print("PASS R464")

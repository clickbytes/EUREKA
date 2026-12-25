"""R453: recompute the numbers shared by the notes R433 to R452. Arithmetic only; no inputs are re-sourced."""
from math import sqrt, log, pi, asin


def close(got, want, rel=0.02, label=""):
    assert abs(got / want - 1) <= rel, (label, got, want)
    print(f"  {label:44s} {got:.4g}  (notes {want:.4g})")


# constants
M, RHO, MH = 2.435e18 * 1e9, 2.8e-11, 88.39e9          # eV, eV^4, eV
CMH4 = 1.579e43
H70, H674 = 7.16e-11, 6.89e-11                          # per year
HBAR_S, YEAR = 6.582e-16, 3.156e7

# leftover potential, delta, epsilon
VN = lambda d, N=10: CMH4 * d**N * 2 ** (2 - N) / ((N - 1) * (N - 2))
dN = lambda N: (RHO * (N - 1) * (N - 2) * 2 ** (N - 2) / (N * CMH4)) ** (1 / N)
for N, w in ((9, 2.24e-6), (10, 8.94e-6), (11, 2.77e-5), (12, 7.11e-5)):
    close(dN(N), w, 0.01, f"delta N={N}")
rho70 = 3 * M**2 * (H70 / YEAR * HBAR_S) ** 2 * 0.7
close(rho70, RHO, 0.02, "rho_DE, H0=70, Omega=0.7")
d_r1 = 3.1e-6 * (1 / 3e-5) ** 0.1
close(d_r1, 8.8e-6, 0.01, "R434 delta at r=1 (from 3e-5)")
close(3.12e-6 * (1 / 2.6e-5) ** 0.1, 8.94e-6, 0.01, "same from R433 slope 2.6e-5")
d10 = dN(10)
eps = sqrt(d10) * MH
close(eps / 1e6, 264, 0.01, "epsilon MeV")
# eta: leftover eta eps^2 v^2 cos theta, with a factor 1 to 2
print(f"  eta = rho/(eps^2 v^2), factor 1..2 (R435: 1.3e-50) {RHO/(eps**2*246e9**2):.2g} .. {2*RHO/(eps**2*246e9**2):.2g}")
Mg = 2.4e27
close(log(M**2 / eps**2), 87.3, 0.005, "S charge-1 = ln(M^2/eps^2)")
close(eps**2 / M**2, 1.2e-38, 0.03, "c = eps^2/M^2")
close(log(Mg**4 / RHO), 276.5, 0.002, "S direct cos N theta")

# free fall
N2 = (1.5 + 2 * sqrt(2.3**2 + 1.5**2)) * 1e-15 / 2.833e-3
close(N2, 2.47e-12, 0.005, "N2")
c = 2 / 7
beta = lambda f, cc=c, n=N2: sqrt(n / (2 * abs(cc + f)))
for f, cc, w, lab in ((.048, c, 1.93e-6, "beta portal .048"), (.081, c, 1.84e-6, "beta portal .081"),
                      (.093, c, 1.82e-6, "beta portal .093"), (.048, 0, 5.10e-6, "beta c=0 .048")):
    close(beta(f, cc, 2.5e-12), w, 0.01, lab)
d = beta(.048, c, 2.5e-12) * sqrt(2) * 9 / 7
close(d, 3.52e-6, 0.005, "d")
close(sqrt(2) * d, 4.97e-6, 0.005, "delta sin theta (R448)")
close(3.1e-6 * 3.5 / 2.2, 4.93e-6, 0.002, "delta sin theta (R434)")

# drift ceilings
x434 = 7 / 9 * 4.93e-6 / 2 * H70 * sqrt(3 * .7)
close(x434, 1.99e-16, 0.005, "R434 x/sqrt(1+w0), f_E=.048")
C = lambda f, cc=c: H70 * sqrt(3 * 2.5e-12 / (2 * abs(cc + f)))
for f, cc, w in ((.048, c, 2.40e-16), (.048, 0, 6.33e-16), (.048, -1, 1.42e-16),
                 (.081, c, 2.29e-16), (.081, 0, 4.87e-16), (.081, -1, 1.45e-16)):
    close(C(f, cc), w, 0.01, f"C f={f} c={cc:.2f}")
close(C(.048) * sqrt(.7), 2.01e-16, 0.005, "x/sqrt(1+w0) .048")
close(C(.081) * sqrt(.7), 1.91e-16, 0.01, "x/sqrt(1+w0) .081")
close(x434 * sqrt((c + .048) / (c + .081)), 1.90e-16, 0.01, "R434 number with f_E=.081")
close(4.93e-6 * sqrt((c + .048) / (c + .081)), 4.70e-6, 0.01, "delta sin theta with f_E=.081")

# 1+w0 thresholds
N5 = (3.1 + 2 * 3.4) * 1e-17 / (0.952 + 0.002)
close(N5, 1.04e-16, 0.005, "N5")
for fp, w in ((.093, 1.09e-16), (.109, 1.11e-16)):
    close((3.1 + 6.8) * 1e-17 / (1 - fp + .002), w, 0.005, f"N5 f_p={fp}")
thr = lambda C_: (N5 / C_) ** 2 / .7
for C_, w in ((2.40e-16, .27), (2.29e-16, .30), (4.87e-16, .065), (1.45e-16, .74)):
    close(thr(C_), w, 0.03, f"1+w0 threshold C={C_}")
close((N5 / 1.99e-16) ** 2, .273, 0.005, "R434 1+w0 at clock bound")
close((1e-17 / 1.99e-16) ** 2, .0025, 0.02, "1+w0 for 1e-17 (ceiling)")
close((1e-17 / (.6 * 1.99e-16)) ** 2, .007, 0.02, "1+w0 for 1e-17 (vacua 0.6)")

# Oklo
r_ok = 4e-9 / 1.8e9
close(r_ok, 2.2e-18, 0.02, "Oklo rate")
close(N5 / r_ok, 47, 0.01, "clock/Oklo (R437 says 45)")
close(4e-7 / .952, 4.2e-7, 0.005, "methanol v/Lambda from 4e-7")
print(f"  methanol from R436's 1.1e-7                  {1.1e-7/.952:.3g}  (R434 uses 4.2e-7)")
close(5e-6 / .952, 5.3e-6, 0.01, "quasar")

# thorium
T = lambda K, s=1.1e-13, r=2.2e-18: 2 * sqrt(2) * s / (r * K)
for K, w in ((1.5e5, .94), (1.19e4, 12), (.89e4, 16), (1e3, 141)):
    close(T(K), w, 0.02, f"T K={K:.3g}")
close(T(1.19e4, r=1.04e-16), .25, 0.02, "T to N5")
close(T(1.19e4, s=1e-12, r=1.04e-16), 2.3, 0.02, "T to N5 at 1e-12")
close(T(1.19e4, s=1.06e-12, r=1.04e-16), 2.4, 0.02, "T to N5 at 1.06e-12")
close(1.45 * (-0.82e4 - 1), -1.19e4, 0.01, "K_q")
close(1.45 * (5900 - 1), 8.6e3, 0.01, "K_q with Beeks K_alpha")

# N12 (Omega_m=.315, H0=67.4)
H0eV = H674 / YEAR * HBAR_S
close(7.40e-30 / H0eV, 5149, 0.005, "m/H0 lower")
close(5.08e-29 / H0eV, 35310, 0.005, "m/H0 upper")
close(pi * HBAR_S / 7.40e-30 / YEAR, 8.9e6, 0.01, "period of u, lower")
for r_, w in ((6.3, .101), (1.006, .93)):
    close(2 / pi * asin(1 / r_), w, 0.02, f"phase fraction r={r_}")

# N12 'largest drift after free fall' moved to Earth charge .081 (envelope scaling)
def conv(val, r_, cc):
    k = sqrt((cc + .048) / (cc + .081))       # beta_new/beta_old
    g = lambda r: sqrt(1 - 1 / r**2) if r > sqrt(2) else r / 2
    return val * k * g(r_ / k) / g(r_), r_ / k

for cc, rows in ((c, ((.31, 6.3), (.18, 1.006))), (0, ((.77, 2.4), (.18, .38)))):
    for v, r_ in rows:
        nv, nr = conv(v, r_, cc) if r_ > 1 else (v, r_ / sqrt((cc + .048) / (cc + .081)))
        print(f"  N12 c={cc:.2f} drift {v} ratio {r_} -> drift {nv:.2f} ratio {nr:.2f} at f_E=.081")
close(conv(.31, 6.3, c)[0], .30, 0.03, "portal lower edge converted")
close(conv(.77, 2.4, 0)[0], .62, 0.03, "c=0 lower edge converted")
print("PASS R453")

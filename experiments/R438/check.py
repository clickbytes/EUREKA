"""R438: arithmetic of the unit conversions only. Inputs are read from print (see NOTES.md)."""
from math import erf, sqrt, isclose

AGE, AGE_HI, CLOCK = 1.8e9, 2.0e9, 1.04e-16

# thresholds: Lambda_3 ~ Lambda_high (m_c m_b m_t)^(2/27)
dlnL = 3 * 2 / 27
assert isclose(dlnL, 2 / 9)
assert isclose(1 - dlnL, 7 / 9)          # u = dln(v/Lambda) = (7/9) dln v = dln X_q = dln X_s

def u_lim(meV, MeV):                     # |u| < shift / |coefficient|
    return meV * 1e-3 / (abs(MeV) * 1e6)

# u,d only (Flambaum-Wiringa, 10 MeV)
for meV, printed in ((20, 2e-9), (73, 7e-9), (26, 2.6e-9)):
    assert abs(u_lim(meV, 10) / printed - 1) < 0.06
assert isclose(u_lim(40, 10), 4e-9)

# Olive et al.: |dE/E| = (2.5..10)e7 |u|, E = 0.0973 eV
a_olive = [k * 0.0973 / 1e6 for k in (2.5e7, 1e8)]
assert 2.4 < a_olive[0] < 2.5 and 9.7 < a_olive[1] < 9.8

# published strange terms
assert abs(u_lim(20, 170) / 1.2e-10 - 1) < 0.03        # Flambaum-Shuryak 2002
assert abs(u_lim(20, 120) / 1.7e-10 - 1) < 0.03        # Flambaum, Munro-Laylim 2022
strange = {"same sign, 10+170": 180, "opposite, -10+100": 90}
for k, a in strange.items():
    print(k, "%.2g .. %.2g" % (u_lim(20, a), u_lim(73, a)))

# Walecka formula dE = V0 (cS K_S - cV K_V - K_N), V0 = 50 MeV
def walecka(ks, kv, kn, cs=7.5, cv=5.5, V0=50.0):
    return V0 * (cs * ks - cv * kv - kn)

ud_mod = walecka(0.081, 0.058, 0.048)    # Berengut et al. 2013 light-quark K, omega = rho
ud_013 = walecka(0.013, 0.034, 0.064)    # FW inputs, unboosted scalar
ud_050 = walecka(0.05, 0.034, 0.064)     # FW's chosen scalar value
kn_s = 44.9 / 938.9                      # FLAG 2024 sigma_s / m_N
a_s = walecka(0.01, 0.02, kn_s)
err_s = 50 * sqrt((7.5 * 0.05) ** 2 + (5.5 * 0.04) ** 2)   # uncorrelated
a_s2 = walecka(0.01, 0.02, kn_s, 8.6, 6.6)
a_old = walecka(0.54, 0.15, 0.19, 8.6, 6.6)
print("u,d: modern %.1f, FW(0.013) %.1f, FW(0.05) %.1f MeV" % (ud_mod, ud_013, ud_050))
print("s: modern %.1f +- %.1f (8.6/6.6: %.1f); 2002 inputs %.0f MeV" % (a_s, err_s, a_s2, a_old))
assert ud_013 < 0 < ud_050 < ud_mod
assert -6 < a_s < -2 and 20 < err_s < 24
assert a_old > 150

# illustrative only: Gaussian a_s, a_ud fixed at 10 MeV
Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
def prob_below(t):
    return Phi((t - 10 - a_s) / err_s) - Phi((-t - 10 - a_s) / err_s)
p1 = prob_below(1.0)
a_clock = 40e-3 / (CLOCK * AGE) / 1e6
p_clock = prob_below(a_clock)
p_stronger = 1 - prob_below(10.0)
print("P(|total|<1 MeV)=%.3f; clock-level |a|=%.2f MeV, P=%.4f; P(stronger)=%.2f" % (p1, a_clock, p_clock, p_stronger))
assert 0.02 < p1 < 0.05 and p_clock < 0.01 and 0.55 < p_stronger < 0.75

# per year
for u in (1e-10, 4e-9, 1e-8):
    print("u<%.0e: %.2g /yr (1.8 Gyr), %.2g (2.0), clock/Oklo %.3g, dln v < %.2g"
          % (u, u / AGE, u / AGE_HI, CLOCK * AGE / u, u * 9 / 7))
assert abs(4e-9 / AGE / 2.2e-18 - 1) < 0.02
assert 46 < CLOCK / (4e-9 / AGE) < 48
print("PASS R438")

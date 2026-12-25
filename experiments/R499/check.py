#!/usr/bin/env python3
"""R499: translation arithmetic for d ln(Yp, D/H) per unit u = ln(v/Lambda_QCD)."""
from fractions import Fraction

def near(x, y, tol=0.06):
    assert abs(x - y) <= tol, (x, y)

# c = 2/7 is the one-loop c, b, t threshold exponent a = 2/9 (d ln Lambda / d ln v)
a19 = Fraction(2, 9)
assert a19 / (1 - a19) == Fraction(2, 7)
c = 2 / 7

# Gravity term: Dent, Stern, Wetterich table 1, d ln Y / d ln G_N
G = {"D": 0.94, "He": 0.36}
grav = {k: 2 * c * g for k, g in G.items()}
near(grav["D"], 0.54, 0.01)
near(grav["He"], 0.21, 0.01)
# same thing as extra relativistic species: Delta N_eff per unit u
near(2 * c * 10.75 / (7 / 4), 3.51, 0.01)

# Deuteron K = d ln B_D / d ln m_q at fixed Lambda
M_PI, B_D = 138.03, 2.2245
near(M_PI / (2 * B_D) * -0.085, -2.64, 0.01)   # Bedaque, Luu, Platter eq. 1.1
near(M_PI / (2 * B_D) * 0.149, 4.62, 0.01)     # Meyer, Meissner eq. 3.8
near(1.25 / 2 * M_PI / B_D * 0.149, 5.78, 0.01)  # per ln v with Lambda ~ v^0.25

# Q = mn - mp, QCD part over total
for qcd, val in ((2.05, 1.59), (2.16, 1.67), (1.87, 1.45), (2.493, 1.93)):
    near(qcd / 1.293, val, 0.01)

# Dent: response matrix C (D, He) times F (per ln v: <phi>, m_e, delta_q, m_hat)
C = {"tau": (0.41, 0.73), "me": (-0.16, -0.71), "Q": (0.83, 1.55), "mN": (3.5, -0.07),
     "BD": (-2.8, 0.68), "BT": (-0.22, 0.0), "B3": (-2.1, 0.0), "B4": (-0.01, 0.0)}
F = {"tau": 4 + 1.52 - 10.4, "me": 1.0, "Q": 1.59, "mN": 0.048,
     "BD": -4.0, "BT": -2.1, "B3": -2.3, "B4": -0.94}
dent = [sum(C[k][i] * F[k] for k in C) for i in (0, 1)]
near(dent[0], 16, 0.4)    # published table 5 sum 1.6+0.46-2.9+17 = 16.16
near(dent[1], -4.5)
near(1.6 + 0.46 - 2.9 + 17, 16.16, 0.01)
near(2.9 + 0.40 - 5.1 - 2.7, -4.5, 0.01)

# Berengut et al. 2013 omits direct Q and m_e terms; Dent entries added
near(1.9 + 0.83 * 1.59 - 0.16, 3.06, 0.01)
near(-4.0 + 1.55 * 1.59 - 0.71, -2.25, 0.01)

# Feng figure 4 (read from the figure)
near((0.2245 - 0.2527) / 0.04 / 0.2462, -2.86, 0.02)
near((2.90 - 2.18) / 0.02 / 2.53, 14.2, 0.2)
near((2.75 - 2.32) / 0.02 / 2.53, 8.5, 0.2)
# Burns figure 4 (read from the figure)
near((2.41 - 2.507) / 0.02 / 2.457, -2.0, 0.05)

def at_fixed_lambda(P, g, a=0.25):
    """Paper slope P per ln v with Lambda ~ v^a, M_Planck fixed -> slope at fixed Lambda."""
    return (P - 2 * g * a) / (1 - a)

# (Yp, D/H) per unit u at c = 0
c0 = {"Dent 2007": (-4.5, 16.2), "Berengut 2013": (-4.0, 1.9),
      "Feng 2026": (-2.9, 14.0),
      "Burns 2024": (at_fixed_lambda(-2.6, G["He"]), at_fixed_lambda(-2.0, G["D"])),
      "Meyer 2024": (at_fixed_lambda(-1.20, G["He"]), at_fixed_lambda(-11.17, G["D"]))}
expect = {"Dent 2007": (-4.3, 16.7), "Berengut 2013": (-3.8, 2.4), "Feng 2026": (-2.7, 14.5),
          "Burns 2024": (-3.5, -2.8), "Meyer 2024": (-1.6, -15.0)}
near(c0["Burns 2024"][0], -3.7); near(c0["Burns 2024"][1], -3.3)
near(c0["Meyer 2024"][0], -1.84); near(c0["Meyer 2024"][1], -15.5)

for name, (he, d) in c0.items():
    total = (he + grav["He"], d + grav["D"])
    near(total[0], expect[name][0])
    near(total[1], expect[name][1])
    print(f"{name:14s} c=0: Yp {he:+.2f} D/H {d:+.2f} | c=2/7: Yp {total[0]:+.2f} D/H {total[1]:+.2f}")

# consistency: A + 2cg equals the chain rule P(1+c) when a = c/(1+c)
a = c / (1 + c)
near(at_fixed_lambda(-1.2, 0.36, a) + grav["He"], -1.2 * (1 + c), 1e-9)

assert all(v[0] < 0 for v in c0.values())
assert min(v[1] for v in c0.values()) < 0 < max(v[1] for v in c0.values())
print("PASS R499")

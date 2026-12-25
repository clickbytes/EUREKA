"""R451: reviewer's recomputation. Inputs are numbers printed in the papers and in STO text; no STO import."""
from math import sqrt


def close(x, y, tol=0.02):
    assert abs(x / y - 1) < tol, (x, y)


# A1. 2112.13195 eqs. (2)-(5)
close(1.45 * (-0.82e4 - 1), -1.19e4)
close(1.45 * (5900 - 1), 8.55e3)
# Same relation if E_C also follows the radius (dr/r = 0.3 dm/m, 0807.4943): K_q = 1.45(Ka-1) - 0.3 Ka
close(1.45 * (5900 - 1) - 0.3 * 5900, 6.8e3)

# A2(i). 0807.4943 eqs. (1), (2): MeV
e_so = -1.04
d_omega = e_so * (-0.22) + (-e_so) * (-1.45)
close(d_omega, -1.28)
close(-1.0 * (1.45 - 0.22), -1.23)          # rounded 1 MeV gives the printed size 1.2
close(1.23e6 / 7.6, 1.6e5, 0.02)

# A2(ii). 2508.07266 eqs. (12), (13), (28)-(30), with dms/ms = dmq/mq as the paper assumes
n_L, n_q, n_s = 0.909, 0.084, 0.043
L = 12 * n_L - 6 * 0.5
q = 12 * (n_q + n_s) - 6 * 0.5
close(L, 7.9)
close(q, -1.5)                               # so the strange term is inside the printed -1.5
close(12 * n_q - 6 * 0.5, -2.0)              # without it
close(L + q, 6.4)
close((12 - 6) * 1.0, 6.0, 0.1)              # N and pion derivatives do not sum to 1
# 0807.4943 Table III, mean over 8 states: N, Delta, pi, V. They do not sum to 1 either
n = [13.31, 13.83, 19.34, 21.34, 15.53, 15.48, 16.09, 17.12]
d = [-10.24, -10.72, -14.92, -16.63, -11.96, -11.88, -12.39, -13.27]
p = [-5.82, -6.07, -8.78, -9.73, -6.91, -6.88, -7.27, -7.76]
v = [40.87, 42.84, 60.46, 67.54, 48.11, 47.81, 50.21, 53.85]
assert sum(map(sum, (n, d, p, v))) / 8 > 40

# A3. timing
T = lambda k: 2 * sqrt(2) * 1.1e-13 / (2.2e-18 * k)
close(T(1.5e5), 0.94)
close(T(0.885e4), 16.0)
close(T(1.19e4), 11.9)

# B. clock bound
old, new = 8.4e-17, (3.1e-17 + 2 * 3.4e-17) / 0.954
close(new, 1.038e-16)
close(new / old, 1.236)
close(2.4e-16 / new, 2.31)
close(1.1e-16 / new, 1.06)
eps, k = 5e-12 / 4.707072615078, 1.19e4
close(2 * sqrt(2) * eps / (old * k), 3.0)
close(2 * sqrt(2) * eps / (new * k), 2.43)
close(old / 2.2e-18, 38.2)
close(new / 2.2e-18, 47)
for fp, b in ((0.093, 1.09e-16), (0.109, 1.11e-16)):
    close(9.9e-17 / (1 - fp + 0.002), b, 0.01)

# B. M180 window: drift at the upper mass edge = dv * xi * H(z_rec) / (1+z_rec)^3, no clock bound enters
H0 = 67.4 / 977.8e9
H_rec = H0 * sqrt(0.315 * 1101**3 + 9.1e-5 * 1101**4 + 1 - 0.315 - 9.1e-5)
low = {xi: 1e-2 * xi * H_rec / 1101**3 * k for xi in (1.0, 1.5)}
close(low[1.0], 1.45e-13)                    # the old text's 1.4e-13 is xi = 1
close(low[1.5], 2.17e-13)                    # the free field, with either bound
trend = 3.3e-16 * k
close(trend / (old * k), 3.93)
close(trend / (new * k), 3.18)
close(trend / low[1.0], 27)
close(trend / low[1.5], 18.1)
close(12 * (old / new) ** (2 / 3), 10.4)
close(17 * (old / new) ** (2 / 3), 14.8)
print("PASS R451")

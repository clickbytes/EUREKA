#!/usr/bin/env python3
"""R488: arithmetic behind the reading on a coefficient of 1e-38. Units: reduced Planck mass M = 1."""
from math import pi, sqrt, log, exp, cos

def close(a, b, rel=0.02):
    assert abs(a / b - 1) < rel, (a, b)

M_GeV = 2.435e18
Mnr = sqrt(8 * pi)                       # G^(-1/2) in units of M
eps = 0.264 / M_GeV                      # 264 MeV
c_need = eps**2
close(c_need, 1.18e-38)
S_need = log(1 / c_need)
close(S_need, 87.3, 0.002)

# action per inserted charge-1 end, S = k M/f
k_heb = pi * sqrt(6) / 8                  # Hebecker et al.: half of S_w = (pi sqrt6/4) M/f
k_au = sqrt(3 * pi) / 8 * Mnr             # Alonso-Urbano: sqrt(3 pi) M_nr/(8 f)
k_throat = (1 - 2 / pi) * k_au            # Kallosh et al. with the throat surface term (0.363)
close(k_heb, 0.962, 0.002)
close(sqrt(3 * pi) / 8, 0.38, 0.02)
close(k_au, 2 * k_heb, 1e-9)              # the printed normalisations differ by a factor 2
close(1 - 2 / pi, 0.363, 0.002)

# Kallosh et al. half action 3 pi^2 M_nr^2 R0^2/8 with R0^4 = 1/(3 pi^3 f^2 M_nr^2), f = 1
R0sq = 1 / sqrt(3 * pi**3 * Mnr**2)
close(3 * pi**2 * Mnr**2 * R0sq / 8, k_au, 1e-9)
# the throat radius at f = M is far below the Planck length: not a controlled solution
r0 = sqrt(R0sq)
assert 0.1 < r0 < 0.2

for name, k in [("Hebecker", k_heb), ("Alonso-Urbano", k_au), ("throat term", k_throat)]:
    f = k / S_need
    print("%-14s S(f=M)=%.2f  e^-S=%.2f  too large by %.1e  f(S=87)=M/%.1f=%.1e GeV"
          % (name, k, exp(-k), exp(-k) / c_need, 1 / f, f * M_GeV))
    assert 1e37 < exp(-k) / c_need < 5e37
    assert 1.9e16 < f * M_GeV < 5.5e16

# radial mode, S ~ log(M_Pl/f), extrapolated to f = M
close(log(1.22e19 / M_GeV), 1.61)

# Gauss-Bonnet: extra factor e^-gamma per wormhole (Kallosh et al.)
g_str = 8 * pi**2 / (4 * pi / 26)         # 8 pi^2/g^2 with g^2/4pi = 1/26
close(g_str, 163, 0.005)
close(S_need - k_heb, 86.3, 0.002)        # gamma needed for the Higgs term
S_cos = log((M_GeV * 1e9)**4 / 2.8e-11)   # M^4 e^-S below rho_DE
close(S_cos, 276.5, 0.002)
for k in (k_heb, k_au):
    assert 255 < S_cos - 10 * k < 268     # gamma needed for an independent charge-10 wormhole
    assert g_str + 10 * k < S_cos         # the string estimate is not enough for it
print("gamma: Higgs term %.0f, independent cos(10 theta) %.0f-%.0f; string estimate %.0f"
      % (S_need - k_heb, S_cos - 10 * k_au, S_cos - 10 * k_heb, g_str))

# Gauged Z_10 does not forbid the operator: k -> k+1 together with theta -> theta - 2 pi/10
N, alpha = 10, 0.7
h = [1.0 + 0.37 * k * k % 3.1 for k in range(N)]     # arbitrary |H_k|^2
def op(th, h):
    return sum(cos(th + 2 * pi * k / N + alpha) * h[k] for k in range(N))
shifted = [h[(k - 1) % N] for k in range(N)]
for th in (0.0, 0.4, 2.1):
    assert abs(op(th - 2 * pi / N, shifted) - op(th, h)) < 1e-12
    assert abs(op(th, h)) > 1e-3

# extra dimension (our estimate): e^(-2 pi M5 R) <= e^-S_need
assert 13 < S_need / (2 * pi) < 14
print("PASS R488")

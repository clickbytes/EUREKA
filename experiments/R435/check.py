#!/usr/bin/env python3
"""R435: sizes of Z_N-breaking sources in the Z_N Higgs-scalar model. Natural units, eV."""
from math import pi, sqrt, log, exp, cos

def close(a, b, rel=0.1):
    assert abs(a / b - 1) < rel, (a, b)

M = 2.435e27                       # reduced Planck mass, = f
mH = 88.4e9; v = 246e9; N = 10
H0 = 1.49e-33
rhoDE = 3 * 0.7 * M**2 * H0**2
eps2 = (156e6)**2
C = 1.6e43                         # |C m_H^4|, R426
close(rhoDE, 2.8e-11, 0.02)

VN = lambda d: C * d**N * 2**(2 - N) / ((N - 1) * (N - 2))
dstar = (rhoDE / (N * VN(1.0)))**(1 / N)            # N V_N = rho_DE
close(dstar, 8.9e-6, 0.03)

# R432 MUST 4: copy 0 mass term -mH^2 (1+eta): theta part of -mu^4/4lambda is eta eps^2 v^2/2 cos(theta)
eta_max = rhoDE / (eps2 * v**2)
close(eta_max, 1.9e-50, 0.05)
assert 1e-50 < eta_max < 2 * eta_max < 5e-50        # factor 2 convention does not matter

# a. matter today: theta part = K (delta/2) rho
d = dstar; K = 0.33
rho_b = 3 * 0.049 * M**2 * H0**2
a_b = K * d / 2 * rho_b
assert a_b < 4e-18 and a_b / rhoDE < 2e-7
invcm = 1.973e-5                                    # 1 cm^-1 in eV
rho_nu = 0.1 * 112 * invcm**3                       # sum m_nu = 0.1 eV
a_nu = 2 * d / 2 * rho_nu                           # m_nu ~ v^2
assert a_nu < 1e-17
rho_c = 3 * 0.26 * M**2 * H0**2
a_c = d * rho_c                                     # worst case: DM mass linear in v^2
assert a_c < 1e-16
assert max(a_b, a_nu, a_c) < 1e-5 * rhoDE

# b. thermal term at T = 160 GeV (amplitude eps^2 T^2/6); today exp(-m_h/T)
a_T = eps2 * (160e9)**2 / 6
close(a_T, 1e38, 0.1)
assert 125e9 / 2.35e-4 > 1e14                       # Boltzmann exponent today

# d. reheating: today a condensate or vev difference
sigma_max = sqrt(16 * pi**2 * 2 * eta_max) * mH     # one shared inflaton, trilinear to H0 only, loop
assert 1e-13 < sigma_max < 1e-12
dm2_max = eta_max * mH**2
assert 1e-28 < dm2_max < 2e-28                      # eV^2

# e. gravity
S_phi = log(M**4 / rhoDE)                           # amplitude M^4 e^-S below rho_DE
close(S_phi, 276.5, 0.01)
S_eta = log(M**2 / (eta_max * mH**2))               # c M^2 e^-S H0^dag H0
close(S_eta, 189, 0.02)
S_wh = sqrt(6) * pi / 8                             # Giddings-Strominger, f = M (from memory)
close(S_wh, 0.96, 0.01)
a_gauged = M**4 * exp(-N * S_wh)                    # Z_N-invariant cos(N theta)
assert a_gauged / rhoDE > 1e115
HH = v**2 / 2
a_dim6 = (HH**3 / M**2) * 3 * d                     # c (H0^dag H0)^3 / M^2, copy 0 only
close(a_dim6, 1.3e8, 0.2)
c6_max = rhoDE / a_dim6
assert 1e-19 < c6_max < 5e-19
a_glue = (3e8)**4                                   # c theta G0 G0 ~ c Lambda^4
assert rhoDE / a_glue < 1e-44
# Z_N-invariant but large spurion c cos(theta+2 pi k/N) on every copy: leftover ~ c^N
c_max = (rhoDE / VN(1.0))**(1 / N)
assert 5e-6 < c_max < 2e-5

# f. portals: thermalisation at T = 100 GeV, rate ~ kappa^2 T < H
T = 100e9
H = sqrt(pi**2 * 106.75 / 90) * T**2 / M
kap = sqrt(H / T)
assert 5e-9 < kap < 3e-8
assert kap**1 < 1e-4 * 0.13                         # far below the quartic: symmetric vacuum stands

# f'. exact Z_N of the total energy with any symmetric portal: toy check, N=10
def E(th):                                          # symmetric function of the shifted masses, with mixing
    u = [1 - 0.3 * cos(th + 2 * pi * k / N) for k in range(N)]
    return sum(x * x * log(x) for x in u) + 0.2 * sum(u[i] * u[(i + 1) % N]**2 for i in range(N))
for m in range(1, N):
    c = sum(E(2 * pi * j / 200) * cos(m * 2 * pi * j / 200) for j in range(200)) / 100
    assert abs(c) < 1e-12, (m, c)

# theta_QCD differing between copies (state choice): chi (v dependence) * delta/2
chi = (75e6)**4
assert rhoDE / (chi * d / 2) < 1e-36

# copies as hot as needed: R426
assert abs((0.3 / (9 * 10.75 / 1.75))**.25 - .27) < .005

for n, x in [("delta*", dstar), ("eta_max", eta_max), ("baryon", a_b), ("nu", a_nu), ("DM worst", a_c),
             ("thermal EW", a_T), ("sigma_max_eV", sigma_max), ("S_phi", S_phi), ("S_eta", S_eta),
             ("gauged cosN / rhoDE", a_gauged / rhoDE), ("dim6", a_dim6), ("c6_max", c6_max),
             ("c_max", c_max), ("kappa_therm", kap)]:
    print("%-20s %.3e" % (n, x))
print("PASS R435")

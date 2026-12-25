#!/usr/bin/env python3
"""Reviewer's independent check of R433 (and a few R435 sizes). Units eV unless said."""
from mpmath import mp, mpf, pi, cos, log, exp, sqrt, diff
mp.dps = 60

f = lambda y: -(1 - y)**2 * log(1 - y)          # per copy, in units of |C m_H^4|

def harmonic(N, d, M=None):
    """cos(N theta) coefficient of the SUM over the N copies, by discrete Fourier projection"""
    M = M or 8 * N
    tot = 0
    for j in range(M):
        th = 2 * pi * j / M
        tot += sum(f(d * cos(th + 2 * pi * k / N)) for k in range(N)) * cos(N * th)
    return 2 * tot / M

for N in range(3, 13):
    d = mpf('0.01')
    claim = mpf(2)**(2 - N) * d**N / ((N - 1) * (N - 2))
    r = harmonic(N, d) / claim
    assert 0 < r - 1 < 3 * d**2, (N, r)          # positive sign, next term O(delta^2)
    print("N=%2d sum-over-copies coefficient / claim = %.8f" % (N, float(r)))

# C from the spectrum (GeV)
s = -12 * mpf('172.7')**4 + 6 * mpf('80.4')**4 + 3 * mpf('91.2')**4 + mpf(125)**4
Cm = s / (64 * pi**2)                            # signed, GeV^4
C = Cm / (mpf(125)**2 / 2)**2
assert Cm < 0 and abs(C + mpf('0.259')) < 0.001 and abs(Cm * 1e36 / mpf('-1.579e43') - 1) < 0.001
print("C = %.4f, C mH^4 = %.4e eV^4" % (float(C), float(Cm * 1e36)))

# V = +V_N cos(N theta), minima at N theta = pi; V_N is already the total; N V_N is the largest slope
rho, N = mpf('2.8e-11'), 10
amp = lambda d: -Cm * mpf('1e36') * harmonic(N, d)
d = (rho * 72 * 2**8 / (N * -Cm * mpf('1e36')))**(mpf(1) / N)
assert abs(d / mpf('8.94e-6') - 1) < 0.002 and amp(mpf('0.01')) > 0
print("delta = %.4e" % float(d))

# R435 sizes, with eps^2 = delta m_H^2 at this delta (R435 used 156 MeV)
mH2 = (mpf('125e9'))**2 / 2
eps2, v, M = d * mH2, mpf('246e9'), mpf('2.435e27')
eta = 2 * rho / (eps2 * v**2)                    # first-harmonic force = leftover force
S1 = log(M**2 / eps2)                            # charge-1 term M^2 e^-S cos(theta_k)|H_k|^2 <= eps^2
print("eps = %.3f GeV, eta_max = %.2e, S_charge1 > %.1f, S_cosN > %.1f, dim6 ungauged S > %.1f"
      % (float(sqrt(eps2) / 1e9), float(eta), float(S1), float(log(M**4 / rho)),
         float(log((v**2 / 2)**3 / M**2 * 3 * d / rho))))
assert abs(sqrt(eps2) / mpf('0.264e9') - 1) < 0.01
assert 1e-50 < eta < 1.5e-50 and 85 < S1 < 90
assert M**2 * exp(-mpf('0.96')) / eps2 > 1e37
assert N * S1 > log(M**4 / rho)
print("PASS R433 review")

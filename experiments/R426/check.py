#!/usr/bin/env python3
"""R426: population effects in the Z_N Higgs-scalar model. Natural units, eV."""
from mpmath import mp, mpf, pi, cos, sin, log, log10, sqrt, binomial

mp.dps = 90
GeV = mpf('1e9')

def close(a, b, rel=0.05):
    assert abs(a / b - 1) < rel, (float(a), float(b))

# ---- inputs
M = mpf('2.435e27'); f = M                      # reduced Planck mass
A = mpf('1e-11'); mh = 125 * GeV; muH2 = mh**2 / 2; lam = mh**2 / (2 * (246 * GeV)**2)
d = A * f / muH2                                # delta = eps^2/m_H^2, sin(theta) ~ 1
eps = sqrt(A * f)
H0 = mpf('1.49e-33'); Om = mpf('0.7'); Ob = mpf('0.049')
rhoDE = 3 * Om * M**2 * H0**2; rho_b = 3 * Ob * M**2 * H0**2
peryear = mpf('7.16e-11') / H0                  # eV -> 1/yr
close(d, mpf('3.12e-6'), 0.01); close(eps, 156e6, 0.01); close(rhoDE, mpf('2.77e-11'), 0.02)

# ---- F01 harmonic cancellation
def harmonic(g, N, m, pts=240):
    """Fourier coefficient of cos(m th) in sum_k g(cos(th + 2 pi k/N))."""
    tot = 0
    for j in range(pts):
        th = 2 * pi * j / pts
        tot += sum(g(cos(th + 2 * pi * k / N)) for k in range(N)) * cos(m * th)
    return tot * (1 if m == 0 else 2) / pts

mp.dps = 40
D = mpf('0.3')
tree = lambda c: (1 - D * c)**2
loop = lambda c: (1 - D * c)**2 * log(1 - D * c)
for N in (5, 10):
    for m in range(1, 2 * N):
        assert abs(harmonic(tree, N, m)) < mpf('1e-30')
        if m % N:
            assert abs(harmonic(loop, N, m)) < mpf('1e-30')
    assert abs(harmonic(loop, N, N)) > mpf('1e-12')
assert abs(harmonic(tree, 2, 2)) > 0.01         # control: N=2 keeps cos 2th at tree level
assert abs(harmonic(loop, 5, 5)) > 1e-7         # control: N=5 is not as good as N=10
bad = lambda c: (1 - D * c)**2 * log(1 - D * c)
unequal = sum(bad(cos(2 * pi * k / 5 + 0.3)) * (2 if k == 0 else 1) for k in range(5))
unequal0 = sum(bad(cos(2 * pi * k / 5 + 1.3)) * (2 if k == 0 else 1) for k in range(5))
assert abs(unequal - unequal0) > 0.1            # control: one special copy, no cancellation

# leading harmonic: -C mH^4 d^N 2^(2-N)/((N-1)(N-2)) cos(N th)
mp.dps = 90
for N in (5, 10):
    D = d
    got = harmonic(loop, N, N, pts=4 * N)
    close(got, -d**N * mpf(2)**(2 - N) / ((N - 1) * (N - 2)), 1e-4)

# one-loop coefficient: V = sum n m^4 (ln m^2 - c)/(64 pi^2)
nm4 = (-12 * mpf('172.7')**4 + 6 * mpf('80.4')**4 + 3 * mpf('91.2')**4 + mpf(125)**4) * GeV**4
C = abs(nm4) / (64 * pi**2)
close(C, mpf('1.58e43'), 0.02)

slope_DE = rhoDE                                # f * rho_DE/f

def VN(N, D=d, CC=C):
    return CC * D**N * mpf(2)**(2 - N) / ((N - 1) * (N - 2))

def Nmin(D):
    return next(N for N in range(3, 40) if N * VN(N, D) < slope_DE)

assert Nmin(d) == 10
close(9 * VN(9) / rhoDE, 20, 0.05)
assert 10 * VN(10) / rhoDE < 1e-3
print("10V10/rhoDE", float(10 * VN(10) / rhoDE))
assert Nmin(d / 10) >= 8 and Nmin(d * 10) <= 13
print("Nmin for delta/10, delta, 10 delta:", Nmin(d / 10), Nmin(d), Nmin(d * 10))
# QCD vacuum energy ~ Lambda^4 ~ (mu^2)^(4/9): harmonic N = binomial coefficient
qcd = (mpf('0.3') * GeV)**4 * abs(binomial(mpf(4) / 9, 10)) * d**10 * mpf(2)**(1 - 10) * 10
assert 10 * qcd / rhoDE < 1e-10

# ---- F02 matter today
K = mpf('0.26')                                 # dln m_N / dln v = 2/9 + (7/9)*0.048
close(mpf(2) / 9 + mpf(7) / 9 * mpf('0.048'), K, 0.01)
dlnv = d / 2                                    # max |dln v/dtheta|
s_m = K * dlnv * rho_b / (M**2 * H0**2)         # force/(f^2 H0^2)
close(s_m, mpf('6.0e-8'))
def thdot(w1):                                  # theta' / H0
    return sqrt(3 * Om * w1)
x = lambda w1: mpf(7) / 9 * dlnv * thdot(w1) * H0 * peryear
close(x(1), mpf('1.26e-16')); close(x(mpf('0.25')), mpf('6.3e-17'))
close(x(mpf('0.1')), mpf('4.0e-17'))
ratio_fr = s_m / (3 * thdot(mpf('0.25'))); close(ratio_fr, mpf('2.8e-8'), 0.1)
ratio_DE = K * dlnv * rho_b / rhoDE; close(ratio_DE, mpf('2.9e-8'), 0.1)
ratio_el = mpf('0.87') * mpf('5.4e-4') / K; assert ratio_el < 3e-3
close(A * sqrt(2) * M / mh**2, mpf('2.2e-6'), 0.02)   # |d_DD|, limit 3.5e-6
g_cm3 = mpf('4.31e18')
meff = lambda rho: sqrt(K * dlnv * rho) / f
hbarc = mpf('1.973e-7')                          # eV m
for rho, R, lim in ((5.5, mpf('6.4e6'), 1e-7), (1.4, mpf('7e8'), 1e-5), (4e14, mpf('1.2e4'), 1e-3)):
    mR = meff(rho * g_cm3) * R / hbarc
    assert mR < lim
    print("m_eff R = %.1e (rho %.1e g/cm3)" % (float(mR), rho))

# ---- F03 early universe. force/theta = d*muH2*(v^2/2 - <HH>_0)
v2 = (246 * GeV)**2
Hrad = lambda T, g: sqrt(pi**2 * g / 90) * T**2 / M
Tsign = sqrt(3 * v2); close(Tsign, 426 * GeV, 0.01)
Tc = 160 * GeV
k = d * muH2 / (f**2 * pi**2 * mpf('106.75') / 90 / M**2)     # s = k (T^2/6 - v^2/2)/T^4
s_th = k * Tc**2 / 6 / Tc**4
s_vac = k * v2 / 2 / Tc**4
close(s_th, mpf('1.3e-8'), 0.1); close(s_vac, mpf('9.6e-8'), 0.1)
# theta_NN + theta_N = s in the radiation era, so total shift <= int |s| dlna
above = k * (1 / (12 * Tc**2) + v2 / (8 * Tc**4))
below = k * v2 / 8 * (1 / (Tc / 2)**4 - 1 / Tc**4)
dth_EW = above + below
assert 1e-7 < dth_EW < 1e-6
Tq = mpf('0.17') * GeV
s_q = d / 2 * mpf(8) / 9 * (mpf('0.3') * GeV)**4 / f**2 / Hrad(Tq, mpf('61.75'))**2
close(s_q, mpf('2.2e-6'), 0.15)
dth_QCD = s_q / 4
dth_m = 3 * K * dlnv * mpf('0.16') * 8          # baryons, ~8 e-folds, upper estimate
assert dth_EW + dth_QCD + dth_m < 3e-6
obs_from_force = mpf(7) / 9 * dlnv * (dth_EW + dth_QCD + dth_m)
assert obs_from_force < 5e-12

# ---- F04 cap independent of history
def cap(D):
    return mpf(7) / 9 * (log((1 + D) / (1 - D)) / 2)
close(cap(d), mpf('2.43e-6'), 0.01)
d_ep = d * mpf('1.6')                           # A at the free-fall limit 1.6e-11 eV
close(cap(d_ep), mpf('3.9e-6'), 0.02)
assert cap(d_ep) < mpf('5.3e-6') < mpf('3e-3') < mpf('1.9e-2')
# dark copies, if as hot as ours at BBN
dN = 9 * mpf('10.75') / mpf('1.75'); close(dN, 55, 0.02)
assert (mpf('0.3') / dN)**mpf('0.25') < 0.28

for name, val in [("delta", d), ("eps_eV", eps), ("C_eV4", C), ("9V9/rhoDE", 9 * VN(9) / rhoDE),
                  ("10V10/rhoDE", 10 * VN(10) / rhoDE), ("matter/slope", ratio_DE), ("s_matter", s_m),
                  ("x(1+w=1)", x(1)), ("x(0.25)", x(mpf('0.25'))), ("s_EWth", s_th), ("s_EWvac", s_vac),
                  ("dth_EW", dth_EW), ("s_QCD", s_q), ("dth_matter", dth_m),
                  ("obs shift from forces", obs_from_force), ("cap", cap(d))]:
    print("%-22s %.3e" % (name, float(val)))
print("PASS R426")

#!/usr/bin/env python3
"""R433: N-th harmonic of the Z_N vacuum energy, derived from the premises. Units eV unless said.

Per copy: mu^2 = m_H^2 (1 - y), y = delta cos(x). V = -mu^4/(4 lam) + sum n m^4 (ln m^2/Q^2 - c)/(64 pi^2),
with every m^2 = a mu^2. Signed C = sum n a^2/(64 pi^2)."""
import sympy as sp
from mpmath import mp, mpf, pi, cos, log, sqrt, quad

y, d = sp.symbols('y delta')
mH2, lam, Q, c = sp.symbols('mH2 lam Q c', positive=True)

# ---- 1. series coefficients of (1-y)^2 ln(1-y)
ser = sp.Poly(sp.series((1 - y)**2 * sp.log(1 - y), y, 0, 25).removeO(), y)
h = lambda n: ser.coeff_monomial(y**n)
for n in range(3, 25):
    assert h(n) == sp.Rational(-2, n * (n - 1) * (n - 2))

def cos_coeff(n, m):
    """coefficient of cos(m x), m>0, in cos(x)^n"""
    if m > n or (n - m) % 2:
        return sp.Integer(0)
    return sp.binomial(n, (n - m) // 2) * sp.Rational(2, 2**n)

# whole per-copy one-loop function with arbitrary Q, constant c and degree-2 counterterms
p0, p1, p2 = sp.symbols('p0 p1 p2')
poly_part = p0 + p1 * (1 - y) + p2 * (1 - y)**2 + (1 - y)**2 * (sp.log(mH2 / Q**2) - c)
assert sp.Poly(sp.expand(poly_part), y).degree() <= 2     # hence no harmonic above 2: Q, c, p_i drop out

# copy sum: sum_k cos(m(x + 2 pi k/N)) = N cos(m x) if N divides m, else 0
for N in range(3, 13):
    for m in range(1, 2 * N + 1):
        s = sum(sp.exp(2 * sp.pi * sp.I * m * k / N) for k in range(N))
        assert abs(complex(sp.N(s, 30)) - (N if m % N == 0 else 0)) < 1e-20

for N in range(3, 13):
    lead = N * h(N) * cos_coeff(N, N)                      # coefficient of delta^N cos(N theta)
    claim = -sp.Rational(2)**(2 - N) / ((N - 1) * (N - 2))
    assert lead == claim, (N, lead, claim)
    # next power in the same harmonic is delta^(N+2)
    assert h(N + 1) * cos_coeff(N + 1, N) == 0
print("series: per unit C mH^4, cos(N theta) coefficient = -2^(2-N) delta^N/((N-1)(N-2)), N=3..12")

# ---- 2. independent: closed form to all orders in delta, against direct quadrature
def exact(N, D):
    r = (1 - sqrt(1 - D * D)) / D
    A, B, E = (1 + r * r)**2 + 2 * r * r, -4 * r * (1 + r * r), 2 * r * r
    s = A * r**N / N + B / 2 * (r**(N - 1) / (N - 1) + r**(N + 1) / (N + 1)) \
        + E / 2 * (r**(N - 2) / (N - 2) + r**(N + 2) / (N + 2))
    return -2 * N * s / (1 + r * r)**2

mp.dps = 50
for N in (3, 5, 10, 12):
    D = mpf('0.3'); M = 16 * N
    g = lambda x: (1 - D * cos(x))**2 * log(1 - D * cos(x))
    num = 0
    for j in range(M):
        th = 2 * pi * j / M
        num += sum(g(th + 2 * pi * k / N) for k in range(N)) * cos(N * th)
    num *= mpf(2) / M
    direct = 2 * N * quad(lambda x: g(x) * cos(N * x), [0, pi]) / pi
    assert abs(num / exact(N, D) - 1) < mpf('1e-6'), (N, num, exact(N, D))
    assert abs(direct / exact(N, D) - 1) < mpf('1e-20')
    small = mpf('1e-5')
    lead = -mpf(2)**(2 - N) * small**N / ((N - 1) * (N - 2))
    assert abs(exact(N, small) / lead - 1) < mpf('1e-9')
print("closed form agrees with quadrature at delta=0.3")

# ---- 3. C from the spectrum
GeV = mpf('1e9')
mh, mt, mW, mZ = 125, mpf('172.7'), mpf('80.4'), mpf('91.2')
mH4 = (mpf(mh)**2 / 2)**2
def nm4(mtop):
    return -12 * mtop**4 + 6 * mW**4 + 3 * mZ**4 + mpf(mh)**4     # Goldstones: m^2 = 0 at the minimum
Cm = nm4(mt) / (64 * pi**2) * GeV**4                               # signed C mH^4
C = Cm / (mH4 * GeV**4)
assert Cm < 0 and abs(-Cm / mpf('1.58e43') - 1) < 0.01
light = -12 * (mpf('4.18')**4 + mpf('1.27')**4) - 4 * mpf('1.777')**4
assert abs(light / nm4(mt)) < 1e-6
ms = nm4(mpf('162.5')) / nm4(mt)
print("C = %.4f, C mH^4 = %.3e eV^4; with MSbar top 162.5 GeV: factor %.3f" % (C, Cm, ms))

# ---- 4. leading-log two-loop correction: V = mu^4 (a1 L + a2 L^2), a2 = (a1/4) dln(a1)/dlnQ
yt, g3, g, gp, l = mpf('0.936'), mpf('1.163'), mpf('0.648'), mpf('0.358'), mpf('0.126')
k16 = 16 * pi**2
dyt = (mpf(9) / 2 * yt**2 - 8 * g3**2 - mpf(9) / 4 * g**2 - mpf(17) / 12 * gp**2) / k16
dlam = (24 * l**2 - 6 * yt**4 + 12 * l * yt**2 + mpf(3) / 8 * (2 * g**4 + (g**2 + gp**2)**2)
        - 3 * l * (3 * g**2 + gp**2)) / k16
dmu = (12 * l + 6 * yt**2 - mpf(9) / 2 * g**2 - mpf(3) / 2 * gp**2) / k16
dlna1 = 4 * dyt + 2 * dmu - 2 * dlam / l          # a1 ~ yt^4 mu^4 / lam^2 (top dominance)
a2a1 = dlna1 / 4
ser2 = sp.Poly(sp.series((1 - y)**2 * sp.log(1 - y)**2, y, 0, 13).removeO(), y)
L0 = log((mpf(mh)**2 / 2) / mt**2)
for N in (9, 10, 11, 12):
    RN = sp.N(ser2.coeff_monomial(y**N) / h(N), 30)
    corr = a2a1 * (2 * L0 + mpf(str(RN)))
    print("N=%d  R_N=%.3f  leading-log two-loop correction %.1f %% (Q = m_t)" % (N, float(RN), float(100 * corr)))
    assert -0.4 < corr < -0.1

# ---- 5. next harmonic and delta values
for N in (9, 10, 11, 12):
    ratio = h(2 * N) * cos_coeff(2 * N, 2 * N) / (h(N) * cos_coeff(N, N))
    assert ratio == sp.Rational((N - 1) * (N - 2), 2**N * 2 * (2 * N - 1) * (2 * N - 2))
rho = mpf('2.8e-11')
VN = lambda N, D, CC=-Cm: CC * D**N * mpf(2)**(2 - N) / ((N - 1) * (N - 2))
delta = {}
for N in (9, 10, 11, 12):
    dl = (rho * (N - 1) * (N - 2) * mpf(2)**(N - 2) / (N * (-Cm)))**(mpf(1) / N)
    assert abs(N * VN(N, dl) / rho - 1) < mpf('1e-30')
    delta[N] = dl
    r2 = float(sp.Rational((N - 1) * (N - 2), 2**N * 2 * (2 * N - 1) * (2 * N - 2))) * dl**N
    print("N=%2d delta=%.4e  2C:x%.3f  C/2:x%.3f  V_2N/V_N=%.1e" % (
        N, float(dl), float(mpf(2)**(-mpf(1) / N)), float(mpf(2)**(mpf(1) / N)), float(r2)))
assert abs(delta[10] / mpf('8.9e-6') - 1) < 0.01
d0 = mpf('1e-11') * mpf('2.435e27') / ((mpf(mh)**2 / 2) * GeV**2)
for N in (9, 10):
    print("R426 check: %d V_%d / rho at delta=%.3e : %.3e" % (N, N, float(d0), float(N * VN(N, d0) / rho)))

# ---- 6. QCD vacuum energy ~ Lambda^4 ~ (mu^2)^(4/9): same harmonic, tiny
for N in (9, 10, 11, 12):
    qcd = (mpf('0.3') * GeV)**4 * abs(sp.N(sp.binomial(sp.Rational(4, 9), N), 30)) * delta[N]**N * mpf(2)**(1 - N) * N
    rel = float(qcd) / float(VN(N, delta[N]))
    print("N=%d QCD / electroweak harmonic = %.1e" % (N, rel))
    assert rel < 1e-6
print("PASS R433")

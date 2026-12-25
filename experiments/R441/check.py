"""R441 arithmetic. Order-of-magnitude estimates only; no physics is verified by this script."""
from math import comb, log, pi, sin, cos

N = 10
M = 2.4e18                 # reduced Planck mass, GeV
rho = 2.8e-11 * 1e-36      # dark energy density, GeV^4
mH, vH2 = 88.0, 246.0**2 / 2
delta = 8.9e-6
eps2 = delta * mH**2       # GeV^2
eps = eps2**0.5
assert abs(eps - 0.264) < 0.003

# gravity / instanton
c = eps2 / M**2
S = -log(c)
alpha = 2 * pi / S
assert 1.1e-38 < c < 1.3e-38 and 87 < S < 88 and 13 < 1/alpha < 15
print(f"c={c:.3e}  S={S:.1f}  1/alpha={1/alpha:.1f}  exp(-2pi*25)={2.718281828**(-2*pi*25):.1e}")
mu = eps2 / (2**0.5 * M)   # trilinear mu*Phi*|H|^2, <Phi>=M/sqrt2 -> 2 mu |Phi| cos = sqrt2 mu f cos
print(f"trilinear mu = {mu*1e9:.2e} eV ; mu/M = {mu/M:.1e}")
print(f"gravity c=1 term M^4 2^(-N/2) / rho = {M**4 * 2**(-N/2) / rho:.1e}")
print(f"same with spurion zeta^N: log10 = {(4*log(M) + N*log(mu/M) - log(rho))/log(10):.0f}")

# Z_N sum identity: harmonics below N cancel
for n in range(1, N):
    assert abs(sum(cos(n * (0.37 + 2*pi*k/N)) for k in range(N))) < 1e-9

# (i) Higgs loop with a cutoff: UV eps^2N/Lambda^(2N-4) against IR delta^N mH^4
for L in (1e3, 1e4, M):
    ln_uv = 4*log(L) + N*log(eps2 / L**2)
    ln_ir = 4*log(mH) + N*log(delta)
    assert abs((ln_uv - ln_ir) - (2*N-4)*log(mH/L)) < 1e-6 and ln_uv < ln_ir
    print(f"Lambda={L:.1e}: log10(UV/IR)={(ln_uv-ln_ir)/log(10):.1f}")

# (ii-a) two light flavours, z=0.47: largest confinement scale allowed
z = 0.47
Lmax = (rho / z**N)**0.25
print(f"z={z}: z^N={z**N:.1e}, Lambda_max={Lmax*1e9:.3f} eV")
assert Lmax * 1e9 < 0.02

# generic: direct = Lambda^4 r^N, r = a*eps^2/Lambda^2
def lmin(a):
    return ((a * eps2)**N / rho)**(1.0 / (2*N - 4))
for a in (1/(16*pi**2), 1.0, 16*pi**2):
    print(f"r={a:.3g} eps^2/L^2 : Lambda_min={lmin(a):.3g} GeV")
assert 100 < lmin(1.0) < 200

# (ii-b) one light flavour, Lambda^3 = condensate, kappa = y*ytilde/m_L = eps^2/Lambda^3, m_L = Lambda
def confining(L):
    kappa = eps2 / L**3
    m = kappa * (vH2 + L**2 / (16*pi**2))
    r = m / L
    return kappa, m, r, L**4 * r**N
for L in (174.0, 1e3, 1e4, (eps2*M)**(1/3)):
    k, m, r, V = confining(L)
    print(f"Lambda={L:.3g}: yy~={k*L:.1e} m={m:.1e} GeV r={r:.1e} N*V/rho={N*V/rho:.1e}")
assert N * confining(1e3)[3] < rho
assert N * confining(100.0)[3] > rho
lo, hi = 10.0, 1e4
for _ in range(80):
    mid = (lo*hi)**0.5
    lo, hi = (mid, hi) if N*confining(mid)[3] > rho else (lo, mid)
print(f"confining estimate: N*V<rho needs Lambda >= {hi:.0f} GeV")

# (ii-c) vector-like fermions, Phi Yukawa gives M_F(1 - ey cos), Higgs Yukawa Y
F = 2.0**(1-N) * N * sum(comb(4, l) * (-1)**l / (N-l) for l in range(5))
assert F > 0
def vlf(MF, Y=1.0):
    ey = 2*pi**2 * eps2 / (Y*MF)**2
    return ey, MF**4 * F * ey**N / (8*pi**2)
for MF in (300.0, 1e3, 3e3):
    ey, V = vlf(MF)
    print(f"M_F={MF:.0f}: eps_y={ey:.1e} y={ey*MF/M:.1e} V/rho={V/rho:.1e}")
assert vlf(3e3)[1] < rho
print(f"F(N)={F:.2e}")
print("PASS R441")

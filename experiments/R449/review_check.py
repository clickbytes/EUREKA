"""Independent review of R449. Own derivation and numbers; does not import check.py."""
from math import sqrt, pi, asin, sin, cos, isclose

EV = 6.582119569e-16 / 3.15576e7          # eV per (1/yr)
H0 = 67.4 / 977.8e9                       # 1/yr
OM, OR = 0.315, 9.1e-5
N2 = 2.5e-12
N5 = (3.1 + 2 * 3.4) * 1e-17 / 0.954
f = 0.048                                 # R448's f_E (v-fraction of the Earth's mass)
K = {"portal c=2/7": 2/7 + f, "c=0": f, "gluon c=-1": abs(-1 + f)}   # |alpha_E/beta| = |c+f_E|
beta = {n: sqrt(N2 / (2 * k)) for n, k in K.items()}

# 1. where 0.337 comes from
b449 = 7 * 3.5e-6 / (9 * sqrt(2))
print(f"R449 beta_max {b449:.4g}; N2/(2 beta^2) = {N2/(2*b449**2):.4f}; c+f = {2/7+f:.4f}; exact beta {beta['portal c=2/7']:.4g}")
assert isclose(N2 / (2 * b449**2), 2/7 + f, rel_tol=0.012)

# 2. exact free field in flat LCDM + radiation: envelope today, per unit phi_ini
def envelope(mH):                          # mH = m/H0; returns A(a=1)/phi_ini
    OL = 1 - OM - OR
    E2 = lambda a: OR / a**4 + OM / a**3 + OL
    dlnE = lambda a: (-4 * OR / a**4 - 3 * OM / a**3) / (2 * E2(a))
    def rhs(N, y, p):
        a = 2.718281828459045**N
        return p, -(3 + dlnE(a)) * p - mH * mH / E2(a) * y
    import math
    lo, hi = -25.0, 0.0                    # start where m = 0.02 H
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mH / sqrt(E2(math.exp(mid))) < 0.02 else (lo, mid)
    N, y, p = lo, 1.0, 0.0
    while True:
        a = math.exp(N)
        w = mH / sqrt(E2(a))               # m/H
        if w > 150:
            break
        h = min(0.02, 0.15 / max(w, 1e-9))
        k1 = rhs(N, y, p)
        k2 = rhs(N + h/2, y + h/2*k1[0], p + h/2*k1[1])
        k3 = rhs(N + h/2, y + h/2*k2[0], p + h/2*k2[1])
        k4 = rhs(N + h, y + h*k3[0], p + h*k3[1])
        y += h/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        p += h/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        N += h
    # WKB amplitude: remove Hubble-friction shift of the velocity
    q = (p + 1.5 * y) / w
    return sqrt(y*y + q*q) * a**1.5

C, DV = 0.25, 0.01
rows = []
M_HI = 1.5 * H0 * sqrt(OM*1101**3 + OR*1101**4) * EV
for mev in [7.4e-30, 1e-29, 3e-29, M_HI]:
    m = mev / EV                            # 1/yr
    env = envelope(m / H0)
    u_pk = DV * env**2                      # peak u today
    A = sqrt(2 * u_pk / C)                  # in units of M
    Ophi = m*m * A*A / (6 * H0**2)
    drift = m * u_pk                        # = 3 C Ophi H0^2 / m
    assert isclose(drift, 3 * C * Ophi * H0**2 / m, rel_tol=1e-12)
    rows.append((mev, u_pk, drift, Ophi))
    print(f"m={mev:.2e}: exact u_peak {u_pk:.3e}  drift/N5 {drift/N5:.3f}  Omega_phi {Ophi:.4f}")

# R449's own envelope (switch H = m/1.5) for like-for-like comparison
def switch_u(mev):
    t = mev / EV / 1.5 / H0
    lo, hi = 0.0, 1e8
    for _ in range(200):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if sqrt(OM*(1+z)**3 + OR*(1+z)**4) < t else (lo, z)
    return DV / (1 + z)**3

def allowed(drift, r):                      # max of drift*|sin 2th| with |cos th| <= 1/r
    x = min(1.0, 1 / r)
    best = max(abs(sin(2*th)) for th in [i*pi/2/20000 for i in range(20001)] if cos(th) <= x + 1e-12)
    formula = 1.0 if r <= sqrt(2) else 2/r*sqrt(1 - 1/r**2)
    assert isclose(best, formula, rel_tol=1e-3)
    return drift * formula

table = {}
for name, k in K.items():
    b = beta[name] if name != "portal c=2/7" else b449
    print(name, f"beta_max={b:.3g}")
    for mev, *_ in rows:
        u = switch_u(mev); drift = mev/EV*u
        r = sqrt(2*C*u) / b
        g = 4*k*C*u / N2 if name != "portal c=2/7" else r*r
        frac = 1.0 if r <= 1 else 2/pi*asin(1/r)
        table[name, mev] = (r, g, allowed(drift, r)/N5, frac)
        print(f"  m={mev:.2e} coupling ratio peak {r:.2f} rms {r/sqrt(2):.2f}; du/dPhi/N2 {g:.2f}; max drift/N5 {table[name,mev][2]:.3f}; phases passing {frac:.3f}")
p = lambda m: table["portal c=2/7", m]
assert 6.2 < p(7.4e-30)[0] < 6.4 and 38 < p(7.4e-30)[1] < 41
assert abs(p(7.4e-30)[2] - 0.31) < 0.01 and 0.89 < p(M_HI)[3] < 0.95      # not "all phases"
assert 0.75 < table["c=0", 7.4e-30][2] < 0.79
q = 0.083   # charge named in STO's quadratic_field.py
print(f"reviewer charge 0.083: peak coupling ratio at lower edge {p(7.4e-30)[0]*sqrt(q/(2/7+f)):.2f}")

# 5. ceiling, both H0
for h in (67.4, 70.0):
    H = h / 977.8e9
    for name, b in beta.items():
        line = [f"{b*H*sqrt(6*o):.3g}({b*H*sqrt(6*o)/N5:.2f})" for o in (0.03, 0.00945, 1e-3)]
        print(f"H0={h} {name}: ceiling at Om=.03,.0095,.001 (/N5) {line}; =N5 at Omega={(N5/(b*H))**2/6:.4f}")
print("PASS R449 review")

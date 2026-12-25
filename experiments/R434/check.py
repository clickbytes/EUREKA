"""R434: hilltop theta with its own energy in H. Plain RK4 as a numerical control of the closed forms.

Units: M = reduced Planck mass = f, time in 1/H0. V/(M^2 H0^2) = l0 + al*cos(N theta).
r = N A / rho_DE with rho_DE = 3*0.7 M^2 H0^2 (today's total), so al = 2.1 r/N.
psi = N theta measured from a maximum of V. x = ln a. l0 is solved so that Omega_DE = 0.7 today.
"""
import math

N, OM, OD = 10, 0.3, 0.7
H0YR = 7.16e-11                              # H0 = 70 km/s/Mpc, per year
D0, DS = 3.1e-6, 3.1e-6 * 3.5 / 2.2          # R426 delta; free-fall ceiling on delta*sin(theta)
SLOPE0 = 3e-5                                # N V_N / rho_DE at D0 (R432)
CLOCK, OKLO, METH, QSO = 1.04e-16, 4e-9, 4.2e-7, 5.3e-6
XI = math.log(1e-3)
delta = lambda r: D0 * (r / SLOPE0) ** (1 / N)
XFF = 7 / 9 * DS / 2 * H0YR                  # drift per unit theta'/H0 at the free-fall ceiling


def run(r, psi_i, steps=3000, xi=XI):
    """From rest at x = xi. Returns dict of histories, self-consistent H, Omega_DE(0) = 0.7."""
    al = 2.1 * r / N

    def integrate(l0):
        def f(x, t, u):                       # u = dtheta/dx
            m = OM * math.exp(-3 * x)
            h2 = (m + (l0 + al * math.cos(N * t)) / 3) / (1 - u * u / 6)
            return u, -(3 - 1.5 * m / h2 - 0.5 * u * u) * u + al * N * math.sin(N * t) / h2, h2
        h = -xi / steps
        x, t, u = xi, psi_i / N, 0.0
        X, T, U, H = [], [], [], []
        for i in range(steps + 1):
            a = f(x, t, u)
            X.append(x); T.append(t); U.append(u); H.append(math.sqrt(a[2]))
            if i == steps:
                break
            b = f(x + h / 2, t + h / 2 * a[0], u + h / 2 * a[1])
            c = f(x + h / 2, t + h / 2 * b[0], u + h / 2 * b[1])
            d = f(x + h, t + h * c[0], u + h * c[1])
            t += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
            u += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
            x = xi + (i + 1) * h
        return X, T, U, H

    l0 = 3 * OD
    for _ in range(60):
        X, T, U, H = integrate(l0)
        v = l0 + al * math.cos(N * T[-1]); kin = 0.5 * (H[-1] * U[-1]) ** 2
        err = 3 * OD - v - kin
        if abs(err) < 1e-11:
            break
        l0 += err
    assert abs(H[-1] - 1) < 1e-9 and l0 - al > 0, (r, psi_i, H[-1], l0)
    dot = [h * u for h, u in zip(H, U)]       # theta'/H0
    w = []
    for t, d in zip(T, dot):
        k = d * d / 2; v = l0 + al * math.cos(N * t)
        w.append((k - v) / (k + v))
    return dict(X=X, T=T, dot=dot, H=H, w=w, l0=l0, al=al, r=r)


def at(s, key, z):
    x = -math.log1p(z); X = s["X"]; h = X[1] - X[0]
    i = min(int((x - X[0]) / h), len(X) - 2); q = (x - X[i]) / h
    return s[key][i] * (1 - q) + s[key][i + 1] * q


def lookback_yr(s, z, n=200):
    x0 = -math.log1p(z); h = -x0 / n
    return sum(h / at(s, "H", math.expm1(-(x0 + (i + .5) * h))) for i in range(n)) / H0YR


def cpl(s):
    """Least-squares w0 + wa(1-a) on a in [1/3, 1], uniform in a."""
    a = [1 / 3 + (2 / 3) * (i + .5) / 100 for i in range(100)]
    y = [at(s, "w", 1 / q - 1) for q in a]; u = [1 - q for q in a]
    mu, my = sum(u) / 100, sum(y) / 100
    wa = sum((p - mu) * (q - my) for p, q in zip(u, y)) / sum((p - mu) ** 2 for p in u)
    return my - wa * mu, wa


def u_past(s, z):
    """Largest |ln(v/Lambda)(z) - today| with sin(theta0) set by free fall, either rolling direction."""
    d = delta(s["r"]); th0 = math.asin(min(1, DS / d))
    dth = s["T"][-1] - at(s, "T", z)
    return max(abs(7 / 9 * d / 2 * (math.cos(th0 + sg * dth) - math.cos(th0))) for sg in (1, -1))


# ---- closed forms (from memory: Dutta-Scherrer 0809.4441; Scherrer-Sen 0712.3450), checked below
def hill(r, psi_i):
    K = math.sqrt(1 + 4 * N * r / 3); tau = math.atanh(math.sqrt(OD))
    G = math.sinh(K * tau) / (K * math.sinh(tau))
    psi0 = psi_i * G
    dot = psi0 / N * 1.5 * math.sqrt(OD) * (K / math.tanh(K * tau) - 1 / math.tanh(tau))
    return K, G, psi0, dot


def slow_roll_1pw(lam):
    s = math.sqrt(OD)
    return lam ** 2 / 3 * (1 / s - (1 / OD - 1) * math.atanh(s)) ** 2


out = {}
RS, PS = (0.1, 0.3, 1.0, 3.0), (0.1, 0.5, 1.0, 1.5, math.pi / 2, 2.5)
for r in RS:
    for p in PS:
        s = run(r, p)
        dot = s["dot"][-1]; w0 = s["w"][-1]
        assert abs(abs(dot) - math.sqrt(max(0, 3 * OD * (1 + w0)))) < 1e-6   # exact identity
        assert abs(dot) <= math.sqrt(12 * OD * r / N) + 1e-9                  # energy ceiling
        nturn = sum(1 for a, b in zip(s["dot"][1:], s["dot"][2:]) if a * b < 0)
        t14 = lookback_yr(s, 0.14)
        u14 = abs(7 / 9 * delta(r) / 2 * (math.cos(math.asin(min(1, DS / delta(r)))) -
                  math.cos(math.asin(min(1, DS / delta(r))) + s["T"][-1] - at(s, "T", .14))))
        ratio = abs(s["T"][-1] - at(s, "T", .14)) / (t14 * H0YR) / abs(dot)   # mean/today rate
        w0f, waf = cpl(s)
        out[r, p] = dict(dot=dot, w0=w0, w05=at(s, "w", .5), w1=at(s, "w", 1), w2=at(s, "w", 2),
                         cw0=w0f, cwa=waf, psi0=N * s["T"][-1], turn=nturn, ratio=ratio,
                         d1=s["T"][-1] - at(s, "T", 1), d2=s["T"][-1] - at(s, "T", 2),
                         dall=s["T"][-1] - at(s, "T", 999), x=XFF * abs(dot), u14=u_past(s, .14),
                         u89=u_past(s, .89), u1=u_past(s, 1), u2=u_past(s, 2), uall=u_past(s, 999),
                         l0=s["l0"] / (3 * OD), t14=t14)

# convergence and start time
a = out[1.0, 0.5]["dot"]
assert abs(run(1.0, .5, steps=6000)["dot"][-1] - a) < 1e-6
assert abs(run(1.0, .5, xi=math.log(1e-2))["dot"][-1] - a) < 2e-3

# closed forms against the integration
for r in RS:
    K, G, psi0, dot = hill(r, 1e-3)
    num = run(r, 1e-3)["dot"][-1]
    assert abs(num / dot - 1) < 0.01, (r, num, dot)
assert abs(hill(1, .1)[0] - 3.786) < .002
for r in (0.005, 0.01):
    num = 1 + run(r, math.pi / 2)["w"][-1]
    assert abs(num / slow_roll_1pw(r) - 1) < 0.03, (r, num, slow_roll_1pw(r))

# drift as a function of 1+w0, free-fall coupling
x_of = lambda opw: XFF * math.sqrt(3 * OD * opw)
assert abs(x_of(0.1) - 6.29e-17) < 2e-19
w_min, w_clock = (1e-17 / XFF) ** 2 / 2.1, (CLOCK / XFF) ** 2 / 2.1
assert 0.002 < w_min < 0.003 and 0.26 < w_clock < 0.28
x_oklo = OKLO / (out[0.3, 1.0]["t14"] * out[0.3, 1.0]["ratio"])
assert 2e-18 < x_oklo < 3.5e-18 and x_oklo < 1e-17
# no table case with drift >= 1e-17 passes the u,d Oklo row
assert all(q["u14"] > OKLO for q in out.values() if q["x"] >= 1e-17)
# R432 comparison at r = 1: fixed background gave 0.255, 0.435, 0.202, 0.084 (not monotonic)
for p, v in ((.1, .255), (.5, .435), (1.0, .202), (1.5, .084)):
    assert abs(out[1.0, p]["dot"] / v - 1) < 0.06, (p, out[1.0, p]["dot"])

# how much of the starting circle gives a drift >= 1e-17 (free-fall coupling)
frac = {}
for r in (0.1, 0.3, 1.0, 3.0):
    ps = [(i + .5) * math.pi / 40 for i in range(40)]        # 0..pi, symmetric
    frac[r] = sum(XFF * abs(run(r, p, steps=800)["dot"][-1]) >= 1e-17 for p in ps) / 40

# largest theta'/H0 over the starting phase
best = {}
for r in (0.1, 0.13, 0.15, 0.3, 1.0, 3.0):
    best[r] = max((abs(run(r, p, steps=800)["dot"][-1]), p) for p in [.02 * 1.12 ** i for i in range(45)] if p < math.pi)
assert XFF * best[0.1][0] < 1e-17 < XFF * best[0.15][0]

# escape from Oklo: tune a turn of the field so that theta(z=0.14) = theta(0) (r = 3)
d14 = lambda p: (lambda s: (s["T"][-1] - at(s, "T", .14), s))(run(3.0, p, steps=1500))
grid = [.1 + .05 * i for i in range(20)]
vals = [d14(p)[0] for p in grid]
lo, hi = next((a, b) for a, b, u, v in zip(grid, grid[1:], vals, vals[1:]) if u * v < 0)
flo = d14(lo)[0]
for _ in range(30):
    mid = (lo + hi) / 2
    if d14(mid)[0] * flo > 0:
        lo = mid
    else:
        hi = mid
tuned = d14(lo)[1]
dr = delta(3.0); th = math.asin(min(1, DS / dr))
uk = lambda p: abs(7 / 9 * dr / 2 * (math.cos(th - d14(p)[0]) - math.cos(th)))
width = 2 * 1e-4 * OKLO / uk(lo + 1e-4)          # range of psi_i with |u(0.14)| < Oklo
turn = (lo, abs(tuned["dot"][-1]), width)
assert XFF * turn[1] > 1e-17 and width < 0.2

if __name__ == "__main__":
    print("max theta'/H0 over start (value, psi_i):", best)
    print("tuned turn r=3 (psi_i, theta'/H0, width in psi_i):", turn)
    print(f"XFF={XFF:.3e}/yr per theta'/H0; 1+w0 for 1e-17: {w_min:.4f}; at clock bound: {w_clock:.3f}; Oklo drift cap {x_oklo:.2e}")
    for r in (0.01, .1, .3, 1, 3):
        K, G, _, _ = hill(r, 1)
        print(f"r={r}: delta={delta(r):.2e} sin_max={DS/delta(r):.2f} K={K:.3f} G={G:.3g} dotmax={math.sqrt(12*OD*r/N):.3f} SR(1+w0)={slow_roll_1pw(r):.4f}")
    for (r, p), q in out.items():
        print(f"r={r} psi_i={p:.2f} " + " ".join(f"{k}={v:.3g}" for k, v in q.items()))
    print("fraction of starts with drift>=1e-17:", frac)
    print("PASS R434")

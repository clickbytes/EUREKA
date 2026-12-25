"""R434 review: independent recomputation. Cosmic time (units 1/H0), M = f = 1, own integrator (RK4 in ln t)."""
import bisect
import math
N, OM, OD = 10, 0.3, 0.7
H0 = 70 / 3.0857e19 * 3.15576e7                       # per year
DS = 3.1e-6 * 3.5 / 2.2                               # free-fall ceiling on delta*sin(theta)
OKLO = 4e-9
delta = lambda r: 3.1e-6 * (r / 3e-5) ** 0.1
K = 7 / 9 / 2                                          # u = ln(v/Lambda) = -K delta cos(theta) + const


def run(r, psi_i, a0=1e-3, n=700):
    al = 3 * OD * r / N
    q0 = math.log(2 / 3 * a0**1.5 / math.sqrt(OM))       # cosmic time of a0

    def f(q, la, th, v, l0):                              # q = ln t, la = ln a
        t = math.exp(q)
        H = math.sqrt(OM * math.exp(-3 * la) + (v * v / 2 + l0 + al * math.cos(N * th)) / 3)
        return t * H, t * v, t * (-3 * H * v + al * N * math.sin(N * th))

    def step(q, y, h, l0):
        k1 = f(q, *y, l0)
        k2 = f(q + h / 2, *[a + h / 2 * b for a, b in zip(y, k1)], l0)
        k3 = f(q + h / 2, *[a + h / 2 * b for a, b in zip(y, k2)], l0)
        k4 = f(q + h, *[a + h * b for a, b in zip(y, k3)], l0)
        return [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]

    def sol(l0):
        h = -q0 / n                                       # ln t from q0 to about 0 (t ~ 1/H0)
        q, y = q0, [math.log(a0), psi_i / N, 0.0]
        Q, Y = [q], [y]
        while y[0] < 0:
            y = step(q, y, h, l0); q += h
            Q.append(q); Y.append(y)
        q, y = Q[-2], Y[-2]
        hl = -y[0] / f(q, *y, l0)[0]
        for _ in range(4):                                # land on a = 1
            z = step(q, y, hl, l0)
            hl -= z[0] / f(q + hl, *z, l0)[0]
        Q[-1], Y[-1] = q + hl, step(q, y, hl, l0)
        return Q, Y

    l0 = 3 * OD
    for _ in range(40):
        Q, Y = sol(l0)
        _, th, v = Y[-1]
        err = 3 * OD - v * v / 2 - l0 - al * math.cos(N * th)
        if abs(err) < 1e-10:
            break
        l0 += err
    V = l0 + al * math.cos(N * th)
    return dict(T=[math.exp(x) for x in Q], Y=Y, t1=math.exp(Q[-1]), th=th, v=v,
                w=(v * v / 2 - V) / (v * v / 2 + V))


def state(q, t):
    i = min(max(bisect.bisect_right(q["T"], t) - 1, 0), len(q["T"]) - 2)
    t0, t1 = q["T"][i], q["T"][i + 1]
    s = (t - t0) / (t1 - t0); h = t1 - t0
    la0, th0, v0 = q["Y"][i]; la1, th1, v1 = q["Y"][i + 1]
    th = ((2*s**3-3*s*s+1)*th0 + (s**3-2*s*s+s)*h*v0 + (-2*s**3+3*s*s)*th1 + (s**3-s*s)*h*v1)
    return la0 + s * (la1 - la0), th, v0 + s * (v1 - v0)


def t_of_z(q, z):
    la = -math.log1p(z)
    for i in range(len(q["Y"]) - 1, 0, -1):
        if q["Y"][i - 1][0] <= la:
            lo, hi = q["T"][i - 1], q["T"][i]
            for _ in range(40):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if state(q, m)[0] < la else (lo, m)
            return lo


def brentq(fn, a, b, xtol=1e-8):
    """Illinois false position."""
    fa, fb = fn(a), fn(b)
    assert fa * fb <= 0, (a, b, fa, fb)
    side = 0
    for _ in range(100):
        c = (a * fb - b * fa) / (fb - fa)
        fc = fn(c)
        if fc == 0:
            return c
        if fc * fb > 0:
            b, fb = c, fc
            if side == -1:
                fa /= 2
            side = -1
        else:
            a, fa = c, fc
            if side == 1:
                fb /= 2
            side = 1
        if abs(b - a) < xtol or abs(fc) < 1e-11:
            return c
    return c


print("H0/yr", H0, "XFF", K * DS * H0, "coef of sqrt(1+w0)", K * DS * H0 * math.sqrt(3 * OD))
XFF = K * DS * H0

print("\n-- table rows (theirs: theta' 0.146, 0.440, -0.40; 1+w0 .010 .092 .075)")
rows = {}
for r, p, th_dot, opw in ((0.3, 1.5, 0.146, 0.010), (1.0, 0.5, 0.440, 0.092), (3.0, 0.5, -0.40, 0.075)):
    q = rows[r, p] = run(r, p)
    print(r, p, "theta'", q["v"], "1+w0", 1 + q["w"], "identity", abs(q["v"]) - math.sqrt(3 * OD * (1 + q["w"])),
          "x", XFF * abs(q["v"]))

q = rows[1.0, 0.5]
t14 = (q["t1"] - t_of_z(q, 0.14)) / H0
print("\nlookback z=0.14 [yr]", t14, "mean-rate bound 4e-9/t", OKLO / t14)

print("\n-- today's drift / |u(0.14)| with sin(theta0)=DS/delta: Oklo cap on x, rolling runs without turn")
caps = []
for r in (0.1, 0.3, 1.0, 3.0, 10.0):
    for p in (0.02, 0.1, 0.5, 1.0, 1.5, 2.5):
        q = run(r, p)
        t = t_of_z(q, 0.14)
        vs = [state(q, t + (q["t1"] - t) * j / 59)[2] for j in range(60)]
        if any(a * b < 0 for a, b in zip(vs, vs[1:])):
            continue
        d = delta(r)
        th0 = math.asin(min(1, DS / d))
        dth = q["th"] - state(q, t)[1]
        for sg in (1, -1):
            u = K * d * abs(math.cos(th0 - sg * dth) - math.cos(th0))
            x = K * d * math.sin(th0) * abs(q["v"]) * H0
            caps.append((OKLO * x / u, r, p, sg))
print("smallest", min(caps), "\nlargest", max(caps))

print("\n-- tuned turn (theirs: psi_i .244, theta' -.26, x 3.6e-17, w0 -.97, width .011, u(.89) 6.6e-7)")
d3 = delta(3.0)
th0 = math.asin(DS / d3)


def diff(p):
    q = run(3.0, p)
    return q["th"] - state(q, t_of_z(q, 0.14))[1]


g = [0.1 + 0.05 * i for i in range(19)]
vals = [diff(p) for p in g]
i = next(i for i in range(len(g) - 1) if vals[i] * vals[i + 1] < 0)
p0 = brentq(diff, g[i], g[i + 1], xtol=1e-9)
q = run(3.0, p0)
u = lambda p, z: (lambda q: K * d3 * abs(math.cos(th0 - (q["th"] - state(q, t_of_z(q, z))[1])) - math.cos(th0)))(run(3.0, p))
lo = brentq(lambda p: u(p, 0.14) - OKLO, p0 - 0.05, p0 - 1e-6)
hi = brentq(lambda p: u(p, 0.14) - OKLO, p0 + 1e-6, p0 + 0.05)
print("psi_i", p0, "theta'", q["v"], "x", XFF * abs(q["v"]), "w0", q["w"], "width", hi - lo, "u(.89)", u(p0, 0.89))
print("psi today", N * q["th"])

print("\n-- discrete sin(theta) allowed by the ten vacua: theta = (psi + s*pi + 2 pi k)/N, s=0 or 1 (sign of V_N)")
for (r, p), q in list(rows.items()) + [((3.0, round(p0, 3)), run(3.0, p0))]:
    smax = DS / delta(r)
    for s in (0, 1):
        sins = [abs(math.sin(q["th"] + (s + 2 * k) * math.pi / N)) for k in range(N)]
        ok = max(x for x in sins if x <= smax)
        print(f"r={r} psi_i={p} s={s}: ceiling sin {smax:.2f}, best allowed {ok:.2f}, "
              f"x={K * delta(r) * ok * abs(q['v']) * H0:.2e} (ceiling {XFF * abs(q['v']):.2e})")

# Sign of V_N: C = sum n m^4/64 pi^2 is negative (top), so V_N = +|..| cos(N theta): theta = 0 is a MAXIMUM of V.
# So copy 0 sits at theta = (psi + 2 pi k)/N (s = 0 above), and theta cannot cross 0 from rest.
assert 6*80.4**4 + 3*91.2**4 + 125**4 - 12*172.7**4 < 0


def u_of(q, th0, z, r, mirror=1):
    dth = mirror * (q["th"] - state(q, t_of_z(q, z))[1])
    return K * delta(r) * abs(math.cos(th0 - dth) - math.cos(th0))


print("\n-- u(0.89): both orientations (which copy we are fixes the sign of sin theta0 against the roll)")
for r, p in ((1.0, 0.5), (3.0, 0.1), (3.0, p0)):
    q = run(r, p); t0 = math.asin(DS / delta(r))
    print(r, round(p, 3), "u(.89) = %.2e / %.2e" % (u_of(q, t0, 0.89, r, 1), u_of(q, t0, 0.89, r, -1)))

print("\n-- Oklo cap on today's drift with the discrete theta0 = (psi0 + 2 pi k)/N, no turn since z=0.14")
caps2 = []
for r in (0.1, 0.3, 1.0, 3.0):
    for p in (0.02, 0.1, 0.5, 1.0, 1.5, 2.5):
        q = run(r, p)
        t = t_of_z(q, 0.14)
        vs = [state(q, t + (q["t1"] - t) * j / 59)[2] for j in range(60)]
        if any(a * b < 0 for a, b in zip(vs, vs[1:])):
            continue
        for k in range(N):
            th0 = q["th"] + 2 * math.pi * k / N
            if abs(math.sin(th0)) * delta(r) <= DS:
                x = K * delta(r) * abs(math.sin(th0) * q["v"]) * H0
                caps2.append((OKLO * x / u_of(q, th0, 0.14, r), r, p, k))
print("largest cap", max(caps2))

print("\n-- turn tuned to theta(0.14) = theta(0) at other r")
for r in (2.0, 3.0, 4.0, 6.0, 10.0):
    def df(p):
        q = run(r, p, n=500)
        return q["th"] - state(q, t_of_z(q, 0.14))[1]
    ps = [0.02 + 2.98 * j / 39 for j in range(40)]
    vs = [df(p) for p in ps]
    for i in range(39):
        if vs[i] * vs[i + 1] < 0:
            p = brentq(df, ps[i], ps[i + 1], xtol=1e-9)
            q = run(r, p)
            sm = DS / delta(r)
            ok = max(a for a in (abs(math.sin(q["th"] + 2 * math.pi * k / N)) for k in range(N)) if a <= sm)
            t0 = math.asin(sm)
            print(f"r={r} psi_i={p:.4f} theta'={q['v']:.2f} w0={q['w']:.3f} x_ceiling={XFF*abs(q['v']):.2e} "
                  f"x_discrete={K*delta(r)*ok*abs(q['v'])*H0:.2e} u(.89) best orientation={min(u_of(q,t0,.89,r,m) for m in (1,-1)):.1e}")

print("max theta' at r=3:", max(abs(run(3.0, 0.02 * 1.12**i, n=400)["v"]) for i in range(45)))

assert abs(rows[0.3, 1.5]["v"] - 0.146) < 0.002 and abs(rows[1.0, 0.5]["v"] - 0.440) < 0.003
assert abs(rows[3.0, 0.5]["v"] + 0.40) < 0.006
assert abs(K * DS * H0 * math.sqrt(2.1) - 1.99e-16) < 2e-18
assert abs(p0 - 0.244) < 0.002 and abs(XFF * abs(run(3.0, p0)["v"]) - 3.6e-17) < 2e-18
assert abs((hi - lo) - 0.011) < 0.002
print("PASS R434 review")

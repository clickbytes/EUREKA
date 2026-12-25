"""R459: independent review of R454. Does not import its check.py. Pure Python.
Units H0 = 1 for the integration; a integrated in ln a until m/H = 12, then in cosmic time."""
from math import sqrt, exp, log, pi, asin, sin, cos

HB, YR = 6.582119569e-16, 3.15576e7
H0yr = 67.4 / 977.8e9                       # 1/yr
H0eV = H0yr * HB / YR
OM, OR, OB = 0.315, 9.1e-5, 0.049
OL = 1 - OM - OR
N2, N5, fE, fN = 2.5e-12, 1.04e-16, 0.081, 0.048
BM = {"portal": sqrt(N2 / (2 * (2/7 + fE))), "c0": sqrt(N2 / (2 * fE))}
MASSES = [7.4e-30, 1e-29, 2e-29, 3e-29, 5.08e-29]


def E(a):
    return sqrt(OM / a**3 + OR / a**4 + OL)


def field(mev, qC=0.0):
    """phi'' + 3H phi' + (m^2 + 3 qC Ob a^-3) phi = 0, phi_ini = 1. qC: charge of cosmic baryons times C."""
    M2, k = (mev / H0eV)**2, 3 * qC * OB
    w2 = lambda a: M2 + k / a**3

    def fN_(N, y, p):
        a = exp(N)
        e2 = OM / a**3 + OR / a**4 + OL
        dl = -(3 * OM / a**3 + 4 * OR / a**4) / (2 * e2)
        return p, -(3 + dl) * p - w2(a) / e2 * y

    N, y, p, t = log(1e-7), 1.0, 0.0, 1e-14 / (2 * sqrt(OR))
    urec, zr = None, -log(1101.0)
    while True:
        a = exp(N)
        r = sqrt(w2(a)) / E(a)
        if urec is None and N >= zr - 1e-12:
            urec = y * y
        if r > 12 and N >= zr - 1e-12:
            break
        h = min(0.01, 0.06 / max(r, 1e-9))
        if urec is None:
            h = min(h, zr - N)
        a1 = fN_(N, y, p)
        a2 = fN_(N + h/2, y + h/2*a1[0], p + h/2*a1[1])
        a3 = fN_(N + h/2, y + h/2*a2[0], p + h/2*a2[1])
        a4 = fN_(N + h, y + h*a3[0], p + h*a3[1])
        t += h / 6 * (1/E(a) + 4/E(exp(N + h/2)) + 1/E(exp(N + h)))
        y += h/6*(a1[0] + 2*a2[0] + 2*a3[0] + a4[0])
        p += h/6*(a1[1] + 2*a2[1] + 2*a3[1] + a4[1])
        N += h
    a = exp(N)
    v = p * E(a)                              # dphi/dt

    def f(a, y, v):
        H = E(a)
        return a * H, v, -3 * H * v - w2(a) * y

    while a < 1 - 1e-13:
        H = E(a)
        h = min(0.07 / sqrt(w2(a)), 0.02 / H, (1 - a) / (a * H))
        b1 = f(a, y, v)
        b2 = f(a + h/2*b1[0], y + h/2*b1[1], v + h/2*b1[2])
        b3 = f(a + h/2*b2[0], y + h/2*b2[1], v + h/2*b2[2])
        b4 = f(a + h*b3[0], y + h*b3[1], v + h*b3[2])
        a += h/6*(b1[0] + 2*b2[0] + 2*b3[0] + b4[0])
        y += h/6*(b1[1] + 2*b2[1] + 2*b3[1] + b4[1])
        v += h/6*(b1[2] + 2*b2[2] + 2*b3[2] + b4[2])
        t += h
    om = sqrt(w2(1.0) - 2.25 * (OL - OR / 3))
    A2 = y * y + ((v + 1.5 * y) / om)**2
    return dict(mev=mev, A2=A2, urec=urec, t0=t)


def derive(s, C=0.25, key="portal", u0=0.01):
    u = u0 * s["A2"]
    D = s["mev"] * YR / HB * u / N5
    r = sqrt(2 * C * u) / BM[key]
    frac = 1.0 if r <= 1 else 2 / pi * asin(1 / r)
    dmax = D if r <= sqrt(2) else D * 2 / r * sqrt(1 - 1 / r**2)
    return dict(ubar=u / 2, D=D, r=r, frac=frac, dmax=dmax)


def show(tag, s, C, key, u0=0.01):
    d = derive(s, C, key, u0)
    print(f"{tag} {key:6s} C={C:<5} m={s['mev']:.3g} ubar={d['ubar']:.3g} D/N5={d['D']:.3f} r={d['r']:.3f} frac={d['frac']:.3f} dmax/N5={d['dmax']:.3f}")
    return d


if __name__ == "__main__":
    free = {m: field(m) for m in MASSES}
    t0 = free[MASSES[0]]["t0"] / H0yr
    print(f"t0={t0/1e9:.3f} Gyr  m t0={MASSES[0]*YR/HB*t0:.0f}..{MASSES[-1]*YR/HB*t0:.0f}  band spacing pi/t0={pi*HB/(t0*YR):.3g} eV")
    R454 = {"portal": ((6.62, .097, .30), (4.95, .129, .31), (2.56, .256, .30), (1.75, .388, .27), (1.07, .764, .18)),
            "c0": ((3.11, .208, .62), (2.33, .283, .60), (1.20, .626, .41), (.82, 1, .29), (.50, 1, .18))}
    for key in BM:
        for m, (r, fr, dm) in zip(MASSES, R454[key]):
            d = show("free", free[m], 0.25, key)
            assert abs(d["r"]/r - 1) < 0.012 and abs(d["frac"] - fr) < 0.012 and abs(d["dmax"] - dm) < 0.012, (key, m, d)
            assert d["dmax"] < 1
    for m, D in zip(MASSES, (1.02, .77, .41, .29, .18)):
        assert abs(derive(free[m])["D"] - D) < 0.008

    print("-- brute force over phase: passes free fall and/or clocks")
    d = derive(free[MASSES[0]])
    n = 100000
    th = [(i + .5) * 2 * pi / n for i in range(n)]
    ff = [x for x in th if d["r"] * abs(cos(x)) <= 1]
    cl = [x for x in th if d["D"] * abs(sin(2*x)) <= 1]
    both = [x for x in ff if d["D"] * abs(sin(2*x)) <= 1]
    print(f"m=7.4e-30: ff {len(ff)/n:.4f} clocks {len(cl)/n:.4f} both {len(both)/n:.4f}")
    assert len(both) == len(ff)
    print(f"charge |c+f_E| below which dmax(c0 row, lower edge) would reach N5: {fE*derive(free[MASSES[0]],0.25,'c0')['dmax']**2:.3f}")

    print("-- u(z=1100)=1 % instead")
    for key in BM:
        for m in (MASSES[0], MASSES[-1]):
            show("zrec", free[m], 0.25, key, 0.01 / free[m]["urec"])

    print("-- same field with the mass induced by cosmic baryons (Ob=0.049, q=c+0.048)")
    for key, c in (("portal", 2/7), ("c0", 0.0)):
        q = c + fN
        for C in (0.25, 1.0, 10.0):
            ms = MASSES if C == 0.25 else (MASSES[0], MASSES[-1])
            for m in ms:
                s = field(m, q * C)
                d = show("baryon", s, C, key)
                base = derive(free[m], C, key)
                print(f"      u_today/free={s['A2']/free[m]['A2']:.3f}  u_rec/u_ini={s['urec']:.3f}  extra m^2/m^2 at z=1100: {3*q*C*OB*1101**3/(m/H0eV)**2:.3g}")
                if key == "portal" and m == MASSES[0]:
                    assert s["A2"] / free[m]["A2"] < {0.25: 0.9, 1.0: 0.6, 10.0: 0.01}[C]
    print("-- window averages (ln r interpolated linearly in ln m between the five masses)")
    for key, wl, wm in (("portal", .30, .39), ("c0", .65, .80)):
        x = [log(m) for m in MASSES]
        y = [log(derive(free[m], 0.25, key)["r"]) for m in MASSES]
        def frac(lm):
            i = max(j for j in range(4) if x[j] <= lm + 1e-12)
            r = exp(y[i] + (y[i+1] - y[i]) * (lm - x[i]) / (x[i+1] - x[i]))
            return 1.0 if r <= 1 else 2 / pi * asin(1 / r)
        g = [x[0] + (x[-1] - x[0]) * (i + .5) / 4000 for i in range(4000)]
        fl = sum(map(frac, g)) / len(g)
        fm = sum(frac(v) * exp(v) for v in g) / sum(map(exp, g))
        print(f"  {key}: uniform in ln m {fl:.3f}, uniform in m {fm:.3f}")
        assert abs(fl - wl) < 0.015 and abs(fm - wm) < 0.015
    print("PASS R459")

"""R611 parts 1 and 2: d ln H0 / d ln m_e by scaling, and from published (shift, H0) pairs.

Plain quadrature only. No cosmology package, no fit, no network.
"""
import math
import sys

# Baseline (near Planck 2018 flat LambdaCDM); densities are omega = Omega h^2.
OM, H, ZSTAR = 0.1424, 0.6736, 1089.9
OR = 4.18e-5  # photons + 3.046 massless neutrinos


def quad(f, a, b, n=4000):
    """Simpson rule."""
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


def dm(om, h, zstar, ok=0.0, onu=0.0):
    """Transverse comoving distance to zstar, in units of c/(100 km/s/Mpc).

    onu: massive-neutrino density, counted as matter and not scaled with m_e."""
    ol = h * h - om - onu - OR - ok

    def e(z):
        a = 1 + z
        return math.sqrt(OR * a**4 + (om + onu) * a**3 + ok * a * a + ol)

    # substitution u = ln(1+z)
    chi = quad(lambda u: math.exp(u) / e(math.exp(u) - 1), 0.0, math.log1p(zstar))
    if abs(ok) < 1e-12:
        return chi
    k = math.sqrt(abs(ok))
    return (math.sinh(k * chi) if ok > 0 else math.sin(k * chi)) / k


def bisect(f, a, b, it=60):
    fa = f(a)
    assert fa * f(b) < 0, "root not bracketed"
    for _ in range(it):
        m = 0.5 * (a + b)
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return 0.5 * (a + b)


def cmb_slope(eps=1e-3, pm=1, pz=1, ps=-1, onu=0.0):
    """d ln h / d ln m_e with omega_cb ~ m_e^pm, z* ~ m_e^pz, D_M(z*) ~ m_e^ps."""
    om = OM - onu
    d0 = dm(om, H, ZSTAR, onu=onu)
    res = []
    for d in (eps, -eps):
        x = 1 + d
        z = (1 + ZSTAR) * x**pz - 1
        h = bisect(lambda hh: dm(om * x**pm, hh, z, onu=onu) - d0 * x**ps, 0.45, 0.95)
        res.append(math.log(h))
    return (res[0] - res[1]) / (math.log1p(eps) - math.log1p(-eps))


def curvature_needed(hslope, eps=1e-3):
    """d omega_k / d ln m_e that keeps theta* when h ~ m_e^hslope."""
    d0 = dm(OM, H, ZSTAR)
    res = []
    for d in (eps, -eps):
        x = 1 + d
        z = (1 + ZSTAR) * x - 1
        res.append(bisect(lambda ok: dm(OM * x, H * x**hslope, z, ok) - d0 / x, -0.01, 0.01))
    return (res[0] - res[1]) / (math.log1p(eps) - math.log1p(-eps))


def sound_horizon_slope(eps=1e-3, pm=1):
    """d ln r_d / d ln m_e with omega_b ~ m_e, omega_cb ~ m_e^pm, z_d ~ m_e."""
    ob, og, zd = 0.02237, 2.473e-5, 1059.9

    def rs(x):
        om = OM * x**pm
        a_d = 1 / ((1 + zd) * x)

        def f(a):
            r = 0.75 * ob * x * a / og
            return 1 / math.sqrt(3 * (1 + r)) / math.sqrt(om * a + OR)

        return quad(f, 0.0, a_d)

    return math.log(rs(1 + eps) / rs(1 - eps)) / (math.log1p(eps) - math.log1p(-eps))


# (id, set, delta %, sig delta, H0, sig H0, H0 base, sig base, H0 base same background)
# set: F = flat LambdaCDM background, K = free curvature, W = w0wa.
# Third-last/second-last: flat LambdaCDM baseline without m_e. Last: baseline with the
# same background (None if not printed / not opened). Asymmetric errors are averaged.
ROWS = [
    ("HC20 P18+BAO(SDSS)",        "F", 0.78, 0.67, 69.1, 1.2, 67.66, 0.42, 67.66),
    ("SV24 P18+DESI1",            "F", 1.21, 0.63, 70.03, 1.06, 67.97, 0.38, 67.97),
    ("SV24 P18+DESI1 +Ok",        "K", 2.52, 1.85, 70.94, 1.23, 67.97, 0.38, 68.51),
    ("ACT P-ACT-LB",              "F", 0.96, 0.60, 69.8, 1.1, 68.22, 0.36, 68.22),
    ("ACT P-ACT-LB +Ok",          "K", 2.2, 1.6, 71.0, 1.7, 68.22, 0.36, None),
    ("SPT3G SPT+DESI2 +Ok",       "K", 1.5, 1.1, 70.1, 1.2, 68.21, 0.31, None),
    ("SPT3G CMB-SPA+DESI2 +Ok",   "K", 1.9, 1.0, 70.8, 1.1, 68.10, 0.24, None),
    ("TS25 ACT+DESI2+SN",         "F", 1.74, 0.65, 70.50, 0.86, 68.36, 0.29, 68.36),
    ("TS25 P-ACT+DESI2+SN",       "F", 0.78, 0.47, 69.41, 0.68, 68.35, 0.27, 68.35),
    ("Smith CMB-A+DESI2+PP",      "F", 1.07, 0.50, 69.62, 0.69, 68.30, 0.28, 68.30),
    ("Smith CMB-A+SDSS+PP",       "F", 0.63, 0.57, 68.61, 0.98, 67.63, 0.39, 67.63),
    ("Smith CMB-A+DESI2",         "F", 1.16, 0.49, 69.85, 0.69, 68.39, 0.29, 68.39),
    ("WC2 CMB+DESI2+SN",          "F", 0.56, 0.48, 69.10, 0.70, 68.39, 0.28, 68.39),
    ("WC2 CMB+DESI2+SN +Ok",      "K", 0.08, 0.72, 68.66, 0.81, 68.39, 0.28, 68.56),
    ("WC2 CMB+DESI2+SN +w0wa",    "W", 0.08, 0.72, 67.59, 0.84, 68.39, 0.28, 67.53),
    ("Cheng CMB+DESI2",           "F", 1.19, 0.70, 69.82, 0.80, 68.57, 0.30, 68.57),
    ("Cheng CMB+DESI2+SN",        "F", 1.08, 0.73, 69.53, 0.79, 68.40, 0.30, 68.40),
    ("Cheng SPA+DESI2",           "F", 1.17, 0.58, 69.84, 0.75, 68.41, 0.27, 68.41),
    ("Cheng SPA+DESI2+SN",        "F", 1.08, 0.57, 69.58, 0.70, 68.29, 0.26, 68.29),
    ("Cheng CMB+DESI2 +Ok",       "K", 1.8, 1.45, 70.4, 1.35, 68.57, 0.30, None),
    ("Cheng CMB+DESI2+SN +Ok",    "K", 0.5, 1.25, 69.0, 1.2, 68.40, 0.30, None),
    ("Cheng SPA+DESI2 +Ok",       "K", 2.0, 1.4, 70.6, 1.35, 68.41, 0.27, None),
    ("Cheng SPA+DESI2+SN +Ok",    "K", 0.64, 1.15, 69.2, 1.1, 68.29, 0.26, None),
]
MIN_DELTA = 0.5  # per cent; below this the ratio is noise


def emp(row, base):
    return math.log(row[4] / base) / math.log1p(row[2] / 100)


def width(row):
    """Degeneracy slope from error inflation (Gaussian, m_e the only added direction)."""
    extra = max(row[5] ** 2 - row[7] ** 2, 0.0)
    return math.sqrt(extra) / row[4] / (row[3] / 100)


def main():
    bad = 0

    def check(name, ok, info):
        nonlocal bad
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {info}")

    s1 = cmb_slope()
    check("control slope (i) within 20% of 3.2", abs(s1 / 3.2 - 1) <= 0.2, f"{s1:.3f}")
    s1nu = cmb_slope(onu=0.00064)
    check("slope (i) with 0.06 eV neutrino as matter", abs(s1nu / 3.2 - 1) <= 0.2, f"{s1nu:.3f}")
    big = [cmb_slope(eps=e) for e in (0.01, 0.02)]
    check("slope (i) at shifts of 1 and 2 %", all(abs(b - s1) < 0.1 for b in big),
          " ".join(f"{b:.3f}" for b in big))

    neg = cmb_slope(pm=0)
    check("negative control (densities held fixed) is rejected by the control",
          abs(neg / 3.2 - 1) > 0.2, f"slope {neg:.3f}")

    drd = sound_horizon_slope()
    check("slope (ii) d ln r_d / d ln m_e = -1", abs(drd + 1) < 1e-3, f"{drd:.4f}")
    drd2 = sound_horizon_slope(pm=2)
    check("r_d slope if omega_cb ~ m_e^2 (Omega_m fixed)", -2 < drd2 < -1, f"{drd2:.3f}")
    check("slope (ii) d ln h / d ln m_e with h r_d fixed", abs(-drd - 1) < 1e-3, f"{-drd:.3f}")
    om_cmb = 1 - 2 * s1
    check("flat: Omega_m is not fixed along (i)", om_cmb < -4, f"d ln Omega_m = {om_cmb:.2f}")
    for hs in (1.0, 1.5):
        k = curvature_needed(hs)
        check(f"curvature for theta* at h slope {hs}", -0.3 < k < 0, f"d omega_k/d ln m_e = {k:.3f}")

    print("row | set | slope vs flat LCDM | slope vs same background | width slope")
    groups = {"F": [], "K": [], "K same": [], "W": []}
    widths = {"F": [], "K": []}
    for r in ROWS:
        use = abs(r[2]) >= MIN_DELTA
        a = emp(r, r[6]) if use else None
        b = emp(r, r[8]) if use and r[8] else None
        w = width(r) if r[1] != "W" else None
        if a is not None:
            groups[r[1]].append(a)
        if b is not None and r[1] == "K":
            groups["K same"].append(b)
        if r[1] in widths:
            widths[r[1]].append(w)
        f = lambda v: "-" if v is None else f"{v:.2f}"
        print(f"     {r[0]} | {r[1]} | {f(a)} | {f(b)} | {f(w)}")

    for key, v in list(groups.items()) + [("width " + k, v) for k, v in widths.items()]:
        if v:
            v = sorted(v)
            med = 0.5 * (v[(len(v) - 1) // 2] + v[len(v) // 2])
            print(f"     range {key}: n={len(v)} min={v[0]:.2f} median={med:.2f} max={v[-1]:.2f}")

    fl = groups["F"]
    check("flat empirical slopes are positive and below slope (i)",
          all(0 < x < s1 for x in fl), f"max/min = {max(fl) / min(fl):.2f}")
    allv = fl + groups["K"]
    check("plan criterion: flat+curved slopes differ by less than a factor 3",
          max(allv) / min(allv) < 3, f"max/min = {max(allv) / min(allv):.2f}")

    if bad:
        print(f"FAIL R611 slopes ({bad})")
        return 1
    print("PASS R611 slopes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

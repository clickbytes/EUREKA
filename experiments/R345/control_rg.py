"""R345 numerical control: two-loop SM running with formulas of Buttazzo et al., arXiv:1307.3536.

A control of published formulas, not evidence by itself. Not called by check.py.
g3, g2, g1 (GUT), y_t, lambda only; V = lambda |H|^4; beta_lambda = d lambda / d ln mu.
Matching at mu = M_t: eqs. (55), (57)-(60). Running: eqs. (96)-(99), (101), to two loops.
Written without opening the reviewer's script; reviewer numbers are copied from review-2.md.
"""
from math import log, pi, sqrt

MPL, MPL_RED = 1.22e19, 2.4e18
MH, AS, DAS = 125.2, 0.1180, 0.0009      # M_h: memory value
MT_POLE, DMT = 172.4, 0.7


def rhs(s):
    g1, g2, g3, y, l = s                  # g squared for gauge and top
    a, b = 1 / (16 * pi**2), 1 / (16 * pi**2)**2
    d1 = g1**2 * (a * 41/10 + b * (44*g3/5 + 27*g2/10 + 199*g1/50 - 17*y/10))
    d2 = g2**2 * (-a * 19/6 + b * (12*g3 + 35*g2/6 + 9*g1/10 - 3*y/2))
    d3 = g3**2 * (-a * 7 + b * (-26*g3 + 9*g2/2 + 11*g1/10 - 2*y))
    dy = y * (a * (9*y/2 - 8*g3 - 9*g2/4 - 17*g1/20)
              + b * (y * (-12*y - 12*l + 36*g3 + 225*g2/16 + 393*g1/80)
                     + 6*l*l - 108*g3**2 - 23*g2**2/4 + 1187*g1**2/600
                     + 9*g3*g2 + 19*g3*g1/15 - 9*g2*g1/20))
    dl = (a * (l * (12*l + 6*y - 9*g2/2 - 9*g1/10) - 3*y**2
               + 9*g2**2/16 + 27*g1**2/400 + 9*g2*g1/40)
          + b * (l*l * (-156*l - 72*y + 54*g2 + 54*g1/5)
                 + l*y * (-3*y/2 + 40*g3 + 45*g2/4 + 17*g1/4)
                 + l * (-73*g2**2/16 + 1887*g1**2/400 + 117*g2*g1/40)
                 + y**2 * (15*y - 16*g3 - 4*g1/5)
                 + y * (-9*g2**2/8 - 171*g1**2/200 + 63*g2*g1/20)
                 + 305*g2**3/32 - 3411*g1**3/4000 - 289*g2**2*g1/160 - 1677*g2*g1**2/800))
    return [2*d1, 2*d2, 2*d3, 2*dy, 2*dl]  # per ln mu = 2 x per ln mu^2


def run(mt, als=AS, mu=MPL, n=80):
    """Return (lambda, beta_lambda) at mu."""
    dm = mt - 173.34
    l = 0.12604 + 0.00206*(MH - 125.15) - 0.00004*dm
    y = 0.93690 + 0.00556*dm - 0.00042*(als - 0.1184)/0.0007
    g2 = 0.64779 + 0.00004*dm
    gY = 0.35830 + 0.00011*dm
    g3 = 1.1666 + 0.00314*(als - 0.1184)/0.0007 - 0.00046*dm
    s = [5*gY*gY/3, g2*g2, g3*g3, y*y, l]
    h = log(mu / mt) / n
    for _ in range(n):
        k1 = rhs(s)
        k2 = rhs([x + h/2*k for x, k in zip(s, k1)])
        k3 = rhs([x + h/2*k for x, k in zip(s, k2)])
        k4 = rhs([x + h*k for x, k in zip(s, k3)])
        s = [x + h/6*(p + 2*q + 2*r + t) for x, p, q, r, t in zip(s, k1, k2, k3, k4)]
    return s[4], rhs(s)[4]


def root(f, a, b, tol=1e-7):
    """Regula falsi (Illinois) inside a sign change."""
    fa, fb = f(a), f(b)
    assert fa * fb < 0, (a, b)
    c, old = a, b
    while abs(c - old) > tol:
        old, c = c, b - fb * (b - a) / (fb - fa)
        fc = f(c)
        if fc * fb < 0:
            a, fa = b, fb
        else:
            fa /= 2
        b, fb = c, fc
    return c


def mt_zero(als=AS, mu=MPL):
    return root(lambda m: run(m, als, mu)[0], 140, 185, 1e-4)


def both(als=AS):
    """(mu, M_t) with lambda = beta = 0: along M_t(mu) with lambda = 0, find beta = 0."""
    x = root(lambda x: run(mt_zero(als, 10**x), als, 10**x)[1], 16.5, 18.8, 1e-4)
    return 10**x, mt_zero(als, 10**x)


if __name__ == "__main__":
    # step-size check and negative control (the running must matter)
    assert abs(run(172.4)[0] - run(172.4, n=800)[0]) < 1e-7
    assert run(172.4)[0] < 0 < run(172.4, mu=1e3)[0]
    print("CONTROL ONLY: published two-loop formulas, not evidence by itself")
    for m in (165, 170, 172.4, 175):
        l, bl = run(m)
        print(f"M_t={m}: lambda(M_Pl)={l:+.5f} beta={bl:+.3e}")
    bmin = min((run(150 + 0.5*i)[1], 150 + 0.5*i) for i in range(61))
    print(f"min beta(M_Pl), M_t 150..180: {bmin[0]:+.3e} at M_t={bmin[1]}")
    m0, m0r = mt_zero(), mt_zero(mu=MPL_RED)
    slope_a = (mt_zero(AS + DAS) - mt_zero(AS - DAS)) / 2
    sig = sqrt(DMT**2 + slope_a**2)
    # matching errors of eqs. (55), (57): +-0.00030 on lambda, +-0.00050 on y_t
    dl_dm = (run(m0 + 0.1)[0] - run(m0 - 0.1)[0]) / 0.2
    th_y = 0.00050 / 0.00556                          # GeV of M_t
    print(f"lambda(M_Pl)=0 at M_t={m0:.2f} (reduced M_Pl {m0r:.2f}); d lambda/dM_t={dl_dm:+.4f}")
    print(f"alpha_s shift of that M_t: {slope_a:.2f} GeV per {DAS}")
    d = MT_POLE - m0
    print(f"distance: {d/DMT:.2f} sigma (M_t only), {d/sig:.2f} (with alpha_s), "
          f"{d/sqrt(sig**2 + th_y**2):.2f} (also y_t matching)")
    mu, mb = both()
    lo, hi = both(AS - DAS), both(AS + DAS)
    sb = sqrt(DMT**2 + ((hi[1] - lo[1]) / 2)**2)
    print(f"lambda=beta=0 at mu={mu:.2e} GeV, M_t={mb:.2f} "
          f"({lo[1]:.2f}..{hi[1]:.2f} for alpha_s -+1 sigma); distance {(MT_POLE-mb)/sb:.2f} sigma")
    # exactly at M_Pl with alpha_s free
    a_star = root(lambda a: run(mt_zero(a), a)[1], 0.095, 0.115, 1e-5)
    print(f"both at exactly M_Pl: alpha_s={a_star:.4f}, M_t={mt_zero(a_star):.1f} (rough extrapolation)")
    print("compare (mine | reviewer):")
    for name, mine, rev in (
            ("min beta(M_Pl)", bmin[0], 1.17e-4), ("M_t lambda=0", m0, 170.86),
            ("M_t lambda=0, reduced", m0r, 170.84), ("lambda at 173.34, alpha_s 0.1184", run(173.34, 0.1184)[0], -0.0151),
            ("beta at 170.97", run(170.97)[1], 1.33e-4), ("mu both (GeV)", mu, 5e17),
            ("M_t both", mb, 170.83), ("alpha_s both at M_Pl", a_star, 0.103),
            ("M_t both at M_Pl", mt_zero(a_star), 164.8)):
        print(f"  {name}: {mine:.5g} | {rev:.5g}")

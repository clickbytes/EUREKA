#!/usr/bin/env python3
"""R614: recompute the pulls of the score sheet. Standard library, no network, reads nothing."""
import math, sys

S, D, A, T, P = "SEED 04680c8", "dessert ca4f395", "AVED d0c3abf", "time-matters ffb6df4", "tm-paradox 97ea813"

def pull(pred, epred, meas, emeas, lo=None, hi=None):
    """(meas - pred)/sqrt(ep^2+em^2); for a range, distance from the nearest edge in meas errors, 0 inside.
    emeas may be (minus, plus): the side toward the prediction is used."""
    def side(x):
        if isinstance(emeas, tuple):
            return emeas[0] if x < meas else emeas[1]
        return emeas
    if lo is not None:
        if lo <= meas <= hi:
            return 0.0
        edge = lo if meas < lo else hi
        return (meas - edge) / side(edge)
    return (meas - pred) / math.hypot(epred or 0.0, side(pred))

# id, commit, pred, epred, lo, hi, meas, emeas, stated |pull| (None: none), mine expected, flag
def r(i, c, pred, ep, meas, em, stated, exp, flag=False, lo=None, hi=None):
    return dict(id=i, c=c, pred=pred, ep=ep, lo=lo, hi=hi, m=meas, em=em, st=stated, exp=exp, flag=flag)

deg = lambda x: x * 180.0
ROWS = [
 r("E1 top pole (MC)",        S, 170.97, .48, 172.57, .29, 2.12, 2.85, True),
 r("E1 top pole (xsec)",      S, 170.97, .48, 172.4, .7, 1.68, 1.68),
 r("E2 alpha_s @172.57",      S, .1220, None, .1180, .0009, 4.5, -4.44),
 r("E2 alpha_s @172.4",       S, .1216, None, .1180, .0009, 4.0, -4.00),
 r("E3 m_tau",                S, 1776.969, None, 1776.93, .09, .43, -0.43),
 r("E5 m_h as written",       S, 126.5, 2.2, 125.20, .11, .59, -0.59),
 r("E5 m_h today's inputs",   S, 128.54, 1.59, 125.20, .11, 2.10, -2.10),
 r("E14 m_t(m_t)",            S, 161.44, .29, 163.3, 2.7, .7, 0.69),
 r("E10 critical top range",  S, None, None, 172.57, .29, None, 4.03, lo=171.3, hi=171.4),
 r("E9 n_s Planck",           S, None, None, .9649, .0042, .42, 0.0, True, lo=.960, hi=.967),
 r("E9 n_s ACT-LB",           S, None, None, .9743, .0034, 2.25, 2.15, lo=.960, hi=.967),
 r("E10 n_s Planck",          S, .97, None, .9649, .0042, 1.21, -1.21),
 r("E10 n_s ACT-LB",          S, .97, None, .9743, .0034, 1.26, 1.26),
 r("E11 Omega_L/Omega_m",     S, None, None, 2.17, 1.0, None, 0.0, lo=0.0, hi=3.0),
 r("E12 n_s Planck",          S, None, None, .9649, .0042, None, 0.0, lo=.962, hi=.966),
 r("E12 n_s ACT-LB",          S, None, None, .9743, .0034, 2.4, 2.44, lo=.962, hi=.966),
 r("E12 running",             S, None, None, .0062, .0052, None, 1.31, lo=-.0007, hi=-.0006),
 r("E6 sin2th12",             S, .304, None, .3092, .0087, .6, 0.60),
 r("E7 sin2th12",             S, .306, None, .3092, .0087, .4, 0.37),
 r("E6 delta IC24",           S, deg(1.529), None, 274, (25, 22), .05, -0.05),
 r("E6 delta IC19 (alt)",     S, deg(1.529), None, 285, (28, 25), .35, 0.35),
 r("E6 sin2th23 IC24",        S, .577, None, .550, (.015, .012), 2.25, -2.25),
 r("E6 sin2th23 IC19 (alt)",  S, .577, None, .562, (.015, .012), 1.25, -1.25),
 r("E7 delta IC24",           S, deg(1.438), None, 212, (41, 26), 1.8, -1.80),
 r("E7 delta IC19 (alt)",     S, deg(1.438), None, 177, (20, 19), None, -4.31),
 r("E7 sin2th23 IC24",        S, .459, None, .470, (.013, .017), .85, 0.85),
 r("E7 sin2th23 IC19 (alt)",  S, .459, None, .561, (.015, .012), None, 6.80),
 r("E8 delta window IC24",    S, None, None, 212, (41, 26), None, -4.15, lo=320, hi=355),
 r("AVED Einstein n_s Planck",   A, None, None, .9649, .0042, .1, 0.0, lo=.9644, hi=.9653),
 r("AVED Einstein n_s P-ACT",    A, None, None, .9709, .0038, 1.5, 1.47, lo=.9644, hi=.9653),
 r("AVED Einstein n_s ACT-LB",   A, None, None, .974, .003, 2.9, 2.90, lo=.9644, hi=.9653),
 r("AVED Einstein n_s ACT-LB2",  A, None, None, .9752, .003, 3.3, 3.30, lo=.9644, hi=.9653),
 r("AVED Einstein n_s SPA+DESI", A, None, None, .9726, .0028, 2.6, 2.61, lo=.9644, hi=.9653),
 r("AVED Jordan n_s Planck",     A, None, None, .9649, .0044, 1.19, -1.20, lo=.9702, hi=.9855),
 r("AVED Jordan n_s ACT-LB",     A, None, None, .974, .003, 0.0, 0.0, lo=.9702, hi=.9855),
 r("AVED wedge n_s ACT-LB",      A, None, None, .974, .003, None, 0.0, lo=.9644, hi=.9855),
 r("AVED alpha_run",             A, None, None, .0062, .0052, 1.26, 1.26, lo=-.00064, hi=-.00037),
 r("D3-008 maser vs Cs",         T, 0.0, None, 2.2e-7, 2.5e-7, None, 0.88),
 r("D3-008 alpha vs potential",  T, 0.0, None, 14e-9, 11e-9, None, 1.27),
 r("OPERA D vs H",               P, 74.5, math.hypot(.5, .3), 100.0, math.hypot(5, 16), None, 1.52),
]

# one independent test per measured quantity: the representative row
TESTS = ["E1 top pole (MC)", "E3 m_tau", "E11 Omega_L/Omega_m", "E9 n_s ACT-LB", "E12 running",
         "E6 sin2th12", "E6 sin2th23 IC24", "E6 delta IC24", "D3-008 maser vs Cs",
         "D3-008 alpha vs potential", "OPERA D vs H"]
# the furthest primary (not "alt") row of each quantity, as a sensitivity
FURTHEST = ["E2 alpha_s @172.57", "E3 m_tau", "E11 Omega_L/Omega_m", "AVED Einstein n_s ACT-LB2", "E12 running",
            "E6 sin2th12", "E6 sin2th23 IC24", "E8 delta window IC24", "D3-008 maser vs Cs",
            "D3-008 alpha vs potential", "OPERA D vs H"]

def hist(vals):
    h = [0, 0, 0, 0]
    for v in vals:
        a = abs(v)
        h[0 if a <= 1 else 1 if a <= 2 else 2 if a <= 3 else 3] += 1
    return h

def main():
    fails, P_ = [], {}
    for x in ROWS:
        v = pull(x["pred"], x["ep"], x["m"], x["em"], x["lo"], x["hi"])
        P_[x["id"]] = v
        inside = x["lo"] is not None and v == 0.0
        d = None if x["st"] is None else abs(abs(v) - x["st"])
        flag = d is not None and d > 0.2
        if abs(v - x["exp"]) > 0.006: fails.append(f"{x['id']}: {v:.4f} != {x['exp']}")
        if flag != x["flag"]: fails.append(f"{x['id']}: flag {flag} unexpected")
        print(f"{x['id']:28s} {x['c']:20s} pull {v:+6.2f}{' inside' if inside else '       '} stated "
              f"{'-' if x['st'] is None else x['st']}{'  FLAG' if flag else ''}")
    # E9 Planck: inside the range, the lab states 0.42 for the point N=60
    n60 = pull(1 - 2 / 60, None, .9649, .0042)
    n55 = pull(1 - 2 / 55, None, .9743, .0034)
    if abs(abs(n60) - .42) > .01 or abs(n55 - 3.14) > .01: fails.append("E9 point pulls")
    print(f"E9 points: N=60 Planck {n60:+.2f}, N=55 ACT-LB {n55:+.2f}")
    for name, a in [("E1 PDG2026 MC", pull(170.97, .48, 172.60, .27)), ("E1 PDG2026 xsec", pull(170.97, .48, 172.1, .6)),
                    ("E10crit PDG2026", pull(None, None, 172.60, .27, 171.3, 171.4)),
                    ("AVED Einstein ACT table 5", pull(None, None, .9743, .0034, .9644, .9653))]:
        print(f"current value: {name}: {a:+.2f}")
    for label, ids, want in [("per quantity, first-sealed row", TESTS, [5, 3, 3, 0]),
                             ("per quantity, furthest row", FURTHEST, [4, 3, 1, 3])]:
        h = hist(P_[i] for i in ids)
        print(f"{label}: n={len(ids)} <=1:{h[0]} 1-2:{h[1]} 2-3:{h[2]} >3:{h[3]}")
        if h != want: fails.append(f"histogram {label} {h} != {want}")
    top = sorted((i for i in P_ if "(alt)" not in i and "@172.4" not in i), key=lambda i: -abs(P_[i]))[:6]
    print("six largest:", "; ".join(f"{i} {P_[i]:+.2f}" for i in top))
    # negative control: swapping predicted and measured flips the sign
    a, b = pull(170.97, .48, 172.57, .29), pull(172.57, .29, 170.97, .48)
    print(f"negative control: {a:+.3f} swapped {b:+.3f}")
    if not (a > 0 > b and abs(a + b) < 1e-9): fails.append("negative control")
    if fails:
        print("\n".join("FAIL " + f for f in fails)); sys.exit(1)
    print("PASS R614")

main()

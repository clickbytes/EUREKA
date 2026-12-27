"""R609: recompute K_D and K_as from table II of arXiv:2611.07864v2 (no network)."""
import math
import sys

HBARC = 197.3269804                      # MeV fm (exact SI)
MPI, S_MPI = 138.1, 2.0                  # MeV, paper appendix B
MN, S_MN = 938.9, 0.7                    # MeV, paper appendix B
BD, S_BD = 2.224566, 0.000002            # MeV, standard deuteron binding energy
AS, S_AS = -23.74, 0.02                  # fm, np 1S0, sign a>0 for bound state
# Nucleon mass fit, paper eq. (C1) and table V
M0, C1, S_C1, G, S_G = 891.9, -0.780e-3, 0.091e-3, 11.2, 1.1   # MeV, MeV^-1
# Table II: (value, error). I=0 row dkappa/dMpi; I=1 row da^-1/dMpi
DKAPPA = {"Weinberg": (-0.56, 0.10), "KSW": (-0.24, 0.19)}
DAINV0 = {"Weinberg": (-0.35, 0.09), "KSW": (-0.16, 0.11)}
DAINV1 = {"Weinberg": (-0.39, 0.06), "KSW": (-0.85, 0.15)}
DKAPPA1 = {"Weinberg": (-0.35, 0.05), "KSW": (-0.77, 0.14)}
MSTAR1 = {"Weinberg": 108.0, "KSW": 127.0}


def mn_of(mpi, c1=C1, g=G):
    return M0 - 4 * c1 * mpi**2 - 3 * g**2 * mpi**3 / (32 * math.pi * M0**2)


def dmn(mpi=MPI, c1=C1, g=G):
    return -8 * c1 * mpi - 9 * g**2 * mpi**2 / (32 * math.pi * M0**2)


def k_d(dkappa, mpi=MPI, mn=MN, bd=BD, slope=None, half=0.5):
    slope = dmn() if slope is None else slope
    s = mn - bd / 2                       # sqrt(M^2 - kappa^2)
    kappa = math.sqrt(mn * bd - bd**2 / 4)
    dbd = 2 * slope * (1 - mn / s) + 2 * kappa * dkappa / s
    return half * mpi / bd * dbd


def k_as(dainv, mpi=MPI, a=AS, half=0.5):
    # ln|a| = -ln|a^-1|; dainv dimensionless (a^-1 and Mpi in the same units)
    return -half * (mpi / HBARC) * a * dainv


def prop(f, pars):
    """Central value and quadrature error; pars = [(value, sigma), ...]."""
    x = [v for v, _ in pars]
    var = 0.0
    for i, (v, s) in enumerate(pars):
        h = 1e-6 * max(abs(v), 1e-6)
        up, dn = list(x), list(x)
        up[i] += h
        dn[i] -= h
        var += ((f(*up) - f(*dn)) / (2 * h) * s) ** 2
    return f(*x), math.sqrt(var)


SLOPE = prop(lambda c, g: dmn(MPI, c, g), [(C1, S_C1), (G, S_G)])


def results(scheme):
    kd = prop(lambda d, m, n, b, sl: k_d(d, m, n, b, sl),
              [DKAPPA[scheme], (MPI, S_MPI), (MN, S_MN), (BD, S_BD), SLOPE])
    ka = prop(lambda d, m, a: k_as(d, m, a),
              [DAINV1[scheme], (MPI, S_MPI), (AS, S_AS)])
    return kd, ka


failed = []


def check(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {detail}")
    if not ok:
        failed.append(name)


EXPECT = {"Weinberg": ((-1.74, 0.30), (-3.24, 0.50)),
          "KSW": ((-0.77, 0.575), (-7.06, 1.25))}

for sch, ((ed, sd), (ea, sa)) in EXPECT.items():
    (kd, ekd), (ka, eka) = results(sch)
    check(f"K_D {sch}", abs(kd - ed) < 0.006 and abs(ekd - sd) < 0.006,
          f"{kd:.3f} +- {ekd:.3f}")
    check(f"K_as {sch}", abs(ka - ea) < 0.006 and abs(eka - sa) < 0.006,
          f"{ka:.3f} +- {eka:.3f}")

check("nucleon mass fit reproduces input M_N", abs(mn_of(MPI) - MN) < 1.0,
      f"{mn_of(MPI):.2f} MeV vs {MN}")
check("nucleon mass slope", abs(SLOPE[0] - 0.593) < 0.002,
      f"dM_N/dM_pi = {SLOPE[0]:.3f} +- {SLOPE[1]:.3f}")
for sch in DKAPPA:
    full = k_d(DKAPPA[sch][0])
    nod = k_d(DKAPPA[sch][0], slope=0.0)
    check(f"drop nucleon term {sch}", 0.02 < abs(full - nod) < 0.08,
          f"K_D {nod:.3f} without, shift {nod - full:+.3f}")

# Effective range consistency at the physical point (paper table III), r0, P0 fixed:
# a^-1 = kappa - r kappa^2/2 + P kappa^4
for iso, kap, r, p, dk, da in (("I=0", 45.8, 1.754, 0.043, DKAPPA, DAINV0),
                               ("I=1", -8.44, 2.68, -0.48, DKAPPA1, DAINV1)):
    k = kap / HBARC
    jac = 1 - r * k + 4 * p * k**3
    for sch in dk:
        pred = dk[sch][0] * jac
        check(f"ERE sign/unit consistency {iso} {sch}",
              abs(pred - da[sch][0]) <= da[sch][1],
              f"dkappa*J = {pred:.3f}, table da^-1 = {da[sch][0]}")

# Negative controls
for sch in DAINV1:
    d = DAINV1[sch][0]
    good = k_as(d)
    check(f"control: wrong sign of a flips K_as {sch}",
          good < 0 and abs(k_as(d, a=-AS) + good) < 1e-12,
          f"{k_as(d, a=-AS):+.3f}")
    check(f"control: dropping m_q ~ M_pi^2 factor doubles K_as {sch}",
          abs(k_as(d, half=1.0) - 2 * good) < 1e-12, f"{k_as(d, half=1.0):.3f}")
    dk = DKAPPA[sch][0]
    check(f"control: dropping the factor doubles K_D {sch}",
          abs(k_d(dk, half=1.0) - 2 * k_d(dk)) < 1e-12, f"{k_d(dk, half=1.0):.3f}")
    # secant slope from the physical point to the unitary pion mass
    sec = -(-0.0452 * HBARC) / (MSTAR1[sch] - MPI)
    bad = d * HBARC / 1000.0             # if the entry were fm^-1 per GeV
    check(f"control: fm^-1/GeV reading rejected {sch}",
          0.5 < sec / d < 1.5 and not 0.5 < sec / bad < 1.5,
          f"secant {sec:.2f}, natural {d}, fm^-1/GeV {bad:.3f}")

# Sensitivities quoted in the notes
for sch in DAINV1:
    alt = k_as(DAINV1[sch][0], a=-22.1)
    check(f"paper isoscalar a=-22.1 fm variant {sch}",
          abs(alt / k_as(DAINV1[sch][0]) - 22.1 / 23.74) < 1e-12, f"K_as {alt:.3f}")
x = MPI**2 / (32 * math.pi**2 * 86.0**2)
fac = 1 - x * (3.0 - 1)
check("next-order m_q(M_pi) factor", 0.97 < fac < 0.99, f"d ln Mpi^2/d ln m_q = {fac:.4f}")

if failed:
    print("FAIL R609:", ", ".join(failed))
    sys.exit(1)
print("PASS R609")

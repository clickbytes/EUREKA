"""R506: convert table II of arXiv:2611.07864 (v2) into d ln X / d ln m_q. Pure Python, no I/O."""
from math import log, pi
HC, MPI, MN = 197.3269804, 138.1, 938.9
# d ln Mpi / d ln m_q: NLO GMOR, lbar3 = 3.4, F = 86.2 MeV
x = 135.0**2 / (32 * pi**2 * 86.2**2)
G = 0.5 * (1 - x * 3.4 + x)
assert abs(G - 0.491) < 0.004
G = 0.494                                  # value adopted (Berengut et al. 2013)
KN = 45.0 / MN                             # nucleon sigma term 45 +/- 10 MeV
KAPPA = (MN * 2.2246)                      # MeV^2
KAPPA = KAPPA**0.5
# table II: (da^-1/dMpi, err, dkappa/dMpi, err, Mpi*)
T = {("W", 0): (-0.35, 0.09, -0.56, 0.10, 213), ("K", 0): (-0.16, 0.11, -0.24, 0.19, 228),
     ("W", 1): (-0.39, 0.06, -0.35, 0.05, 108), ("K", 1): (-0.85, 0.15, -0.77, 0.14, 127)}

def kd(s):
    _, _, dk, e, _ = T[s, 0]
    f = 2 * MPI / KAPPA * G
    return f * dk - KN, abs(f) * e

def kas(s, a_fm=-23.7):
    da, e, _, _, _ = T[s, 1]
    f = -MPI / (HC / a_fm) * G
    return f * da, abs(f) * e

for s, d, a in (("W", -1.72, -3.20), ("K", -0.76, -6.96)):
    print(s, "K_D = %.2f +/- %.2f" % kd(s), " K_as = %.2f +/- %.2f" % kas(s),
          " (a_s=-22.1: %.2f)" % kas(s, -22.1)[0])
    assert abs(kd(s)[0] - d) < 0.01 and abs(kas(s)[0] - a) < 0.01

# route check: -kappa = -1/a - r kappa^2/2 + P0 kappa^4 (fm units); first order in Mpi
def route(s, iso):
    ainv, r, P0, k = {0: (0.185, 1.754, 0.043, 45.8 / HC), 1: (-0.0452, 2.68, -0.48, -8.44 / HC)}[iso]
    assert abs(k - (ainv + r * k**2 / 2 - P0 * k**4)) < 0.004
    da, ea, dk, ek, _ = T[s, iso]
    fixed_r = da / (1 - r * k + 4 * P0 * k**3)
    need = (dk - fixed_r) * (1 - r * k) / (k**2 / 2) / HC      # dr/dMpi in fm per MeV
    print(s, iso, "fixed-r dkappa %.3f, table %.2f, dr/dMpi needed %.4f fm/MeV" % (fixed_r, dk, need))
    assert abs(fixed_r - dk) < ek
    return need

for s in "WK":
    need = route(s, 0)
    assert abs(need - (2.15 - 1.754) / (199 - 138.1)) < 0.004   # table III slope of r0
    route(s, 1)

# unitary pion mass: linear extrapolation of a^-1 versus printed Mpi*
for (s, iso), v in T.items():
    ainv = {0: 0.185, 1: -0.0452}[iso] * HC
    m = MPI - ainv / v[0]
    print(s, iso, "linear Mpi* %.0f, printed %d" % (m, v[4]))
    assert (m - MPI) * (v[4] - MPI) > 0
    if iso == 1:            # singlet is close to linear; the deuteron is strongly curved
        assert abs(m - v[4]) < 8
    # triplet scattering length
    if iso == 0:
        print(s, "K_at = %.2f" % (-MPI / (HC / 5.42) * G * v[0]))
print("PASS R506")

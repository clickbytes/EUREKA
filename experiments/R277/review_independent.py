"""Independent exact checks for the R277 review. Imports no author code and reads no register."""
import sympy as sp

b, w = sp.symbols("beta omega", positive=True)
n = sp.symbols("n", integer=True, positive=True)

# F01. Floor from a finite partition sum: each term is at most Z.
x = sp.symbols("x", positive=True)                       # x = exp(-beta*unit)
levels = [-5, -1, 0, 3]
Z = sum(x**e for e in levels)
for e in levels:
    assert all(c >= 0 for c in sp.Poly(sp.expand((Z - x**e) * x**5), x).coeffs())

# GEN model: with the energy H = w(n1 - n2) in the weight there is NO normalisable state.
# The sum over n2 alone already diverges, so the model breaks "exp(-beta H)/Z exists" too.
assert sp.limit(sp.exp(b * w * n), n, sp.oo) == sp.oo
# Lattice model, energy counted from the EMPTY configuration: the factors 1 + e^{-beta m} -> oo.
# (Second round: this does not show that no trace-class weight exists. See the end of this file.)
assert sp.limit(1 + sp.exp(b * n), n, sp.oo) == sp.oo

# Classical dips: exponent of the n-th bound term -> -oo for every beta.
assert sp.limit(-n**4 + b * n**3, n, sp.oo) == -sp.oo
# Negative control: width exp(-n^3) with depth n^3 fails for beta > 1.
assert sp.limit(-n**3 + 2 * n**3, n, sp.oo) == sp.oo

# F02. Swap identity on a 3-level space, psi an eigenvector of rho with eigenvalue p, phi = e2.
p, q, r = sp.symbols("p q r", positive=True)
m = sp.symbols("m")
h = sp.symbols("h11 h22 h33", real=True)
g12, g13, g23 = sp.symbols("g12 g13 g23")
H = sp.Matrix([[h[0], g12, g13], [sp.conjugate(g12), h[1], g23],
               [sp.conjugate(g13), sp.conjugate(g23), h[2]]])
rho = sp.Matrix([[p, 0, 0], [0, q, m], [0, sp.conjugate(m), r]])
U = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
lhs = sp.trace(H * (U * rho * U - rho))
e1, e2 = sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0])
Q = sp.diag(0, 0, 1)
ip = lambda a, c: (a.H * c)[0]
cross = ip(H * e1, Q * rho * e2) - ip(H * e2, Q * rho * e2)
rhs = (p - q) * (h[1] - h[0]) + cross + sp.conjugate(cross)
assert sp.expand(lhs - rhs) == 0

# F03. E >= 0 for all boosted states already forces E >= |p| (c = 1):
# a spacelike P has a boost with negative energy, so a tachyon cannot satisfy "all E >= 0".
E, P = sp.Integer(3), sp.Integer(5)
v = sp.Rational(4, 5)
assert (E - v * P) < 0
# Hence CPM is implied by REL, FIN, FVL and "E >= 0 in every frame". Exact form:
# if 0 <= E < P then v = (E/P + 1)/2 < 1 gives E - vP = (E - P)/2 < 0.
Es, Ps = sp.symbols("E P", positive=True)
assert sp.simplify(Es - (Es / Ps + 1) / 2 * Ps - (Es - Ps) / 2) == 0

# F04. Mixed case with explicit Dirac spinors: a at rest, two c momenta along z.
k1, k2, d, mass = sp.symbols("k1 k2 d mass", real=True)
u = sp.Matrix([1, 0, 0, 0])


def vspinor(k):                                   # positive-norm v-type spinor, spin up, up to norm
    en = sp.sqrt(k**2 + mass**2)
    return sp.Matrix([k / (en + mass), 0, 1, 0])


M = lambda k, z: (u.H * vspinor(k))[0] * sp.exp(sp.I * k * z)
coef = sp.simplify(M(k1, d) * M(k2, 0) - M(k2, d) * M(k1, 0))
val = coef.subs({k1: 1, k2: 2, mass: 1, d: 1})
assert abs(sp.N(val, 30)) > sp.Rational(1, 100)
assert coef.subs(d, 0) == 0                        # negative control: same point
assert sp.simplify(coef.subs(k2, k1)) == 0         # negative control: same momentum


def apply(state, mode, create):
    """modes 0 (boson a), 1 and 2 (fermions c)."""
    out = {}
    for occ, amp in state.items():
        o = list(occ)
        if mode == 0:
            if not create and o[0] == 0:
                continue
            f = sp.sqrt(o[0] + 1) if create else sp.sqrt(o[0])
        else:
            if o[mode] == (1 if create else 0):
                continue
            f = -1 if (mode == 2 and o[1]) else 1
        o[mode] += 1 if create else -1
        out[tuple(o)] = out.get(tuple(o), 0) + f * amp
    return out


M1x, M2x, M1y, M2y = sp.symbols("M1x M2x M1y M2y")


def X(state, coeffs):
    out = {}
    for j, cf in zip((1, 2), coeffs):
        for k, a in apply(apply(state, j, False), 0, True).items():
            out[k] = out.get(k, 0) + cf * a
    return out


s = {(0, 1, 1): 1}
xy = X(X(s, (M1y, M2y)), (M1x, M2x))
yx = X(X(s, (M1x, M2x)), (M1y, M2y))
c = sp.expand(xy.get((2, 0, 0), 0) - yx.get((2, 0, 0), 0))
assert c != 0
assert sp.expand(c**2 - (2 * sp.sqrt(2) * (M1x * M2y - M2x * M1y))**2) == 0

# F05. Spohn formula (15): the ENERGY decay time of the fast mode is 1/(2 gamma_+).
e, cl, me, eps0, pi = (1.602176634e-19, 299792458.0, 9.1093837015e-31,
                       8.8541878128e-12, 3.141592653589793)
tau = e**2 / (6 * pi * eps0 * me * cl**3)
wc, wz = 2 * pi * 164e9, 2 * pi * 62e6
root = (wc**2 - 2 * wz**2) ** 0.5
wp = (wc + root) / 2
wm = wz**2 / (2 * wp)                              # stable form of the small root
gp = tau * wp**3 / (wp - wm)
gm = tau * wm**3 / (wp - wm)
assert 0.074 < 1 / (2 * gp) < 0.076                # the paper's 8e-2 s is reproduced
assert 1e20 < 1 / (2 * gm) < 5e20                  # the paper's 3e14 s is not

# ---- Second round ----
# Lattice, energy counted from the FILLED SEA (occupied for m < 0, empty for m > 0):
# H' = sum_{m>0} m x_m + sum_{m<0} |m| (1 - x_m) >= 0 differs from H_box by a constant, and the
# product state of the box is exactly exp(-beta H')/Z'.  y = exp(-beta) as a rational number.
from itertools import product as cfgs
y = sp.Rational(1, 3)
for half in (1, 2, 3):
    sites = list(range(-half, half + 1))
    Zp = sp.prod([1 + y**abs(s_) for s_ in sites])
    shift = sum(-s_ for s_ in sites if s_ < 0)
    for occ in cfgs((0, 1), repeat=len(sites)):
        state = sp.prod([(y**s_ if o else 1) / (1 + y**s_) for s_, o in zip(sites, occ)])
        Hbox = sum(s_ * o for s_, o in zip(sites, occ))
        Hsea = sum(s_ * o if s_ >= 0 else -s_ * (1 - o) for s_, o in zip(sites, occ))
        assert Hsea == Hbox + shift and Hsea >= 0      # same motion, floor zero
        assert state == y**Hsea / Zp                   # one normalised weight
# Z' converges as the box grows: log Z' <= log 2 + 2 sum_{n>=1} e^{-beta n} < oo.
k = sp.symbols("k", integer=True, positive=True)
assert sp.summation(sp.Rational(1, 3)**k, (k, 1, sp.oo)) == sp.Rational(1, 2)

# F03. A future and a past particle, each causal, have a SPACELIKE total (c = 1, m = 1).
g, vel = sp.Rational(5, 4), sp.Rational(3, 5)
P1 = (g, g * vel)
P2 = (-g, g * vel)
assert P1[0]**2 - P1[1]**2 > 0 and P2[0]**2 - P2[1]**2 > 0
tot = (P1[0] + P2[0], P1[1] + P2[1])
assert tot[0]**2 - tot[1]**2 < 0                        # so CPM must be a statement about parts

print("PASS R277 review")

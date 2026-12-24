"""Independent exact checks for the R274 review.

Imports none of the author's code. Reads reconstruction/premises.json (the source
ledger, not a generated register). No simulation.
"""
import itertools
import json
import subprocess
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]


# ---- affine Lie closures ------------------------------------------------
def closure(gens):
    basis = []

    def add(m):
        if sp.Matrix([list(b) for b in basis + [m]]).rank() > len(basis):
            basis.append(m)

    for g in gens:
        add(g)
    i = 0
    while i < len(basis):
        for j in range(i):
            add(basis[i] * basis[j] - basis[j] * basis[i])
        i += 1
    return basis


def rotation(n, i, j):
    m = sp.zeros(n)
    m[i, j], m[j, i] = 1, -1
    return m


def about(A, p):
    n = A.shape[0]
    m = sp.zeros(n + 1)
    m[:n, :n] = A
    m[:n, n] = -A * sp.Matrix(p)
    return m


# Flat space: two centres in D=2 and D=3 give every rigid motion; one centre does not.
for D, full in ((2, 3), (3, 6)):
    rots = [rotation(D, i, j) for i, j in itertools.combinations(range(D), 2)]
    p, q = [0] * D, [1] + [0] * (D - 1)
    assert len(closure([about(r, p) for r in rots] + [about(r, q) for r in rots])) == full
    assert len(closure([about(r, p) for r in rots])) == len(rots)

# Lorentz (c=1): observer u at rest, u' boosted by v=4/5.
rest = []
for i, j in ((1, 2), (1, 3), (2, 3)):
    rest.append(rotation(4, i, j))
B = sp.eye(4)
B[0, 0] = B[1, 1] = sp.Rational(5, 3)
B[0, 1] = B[1, 0] = sp.Rational(4, 3)
eta = sp.diag(-1, 1, 1, 1)
assert B.T * eta * B == eta
moving = [B * r * B.inv() for r in rest]
at = lambda gens, ev: [about(g, ev) for g in gens]
O = (0, 0, 0, 0)
# Three observer-event pairs already suffice when q-p is not along u.
q = (0, 0, 1, 0)
assert len(closure(at(rest, O) + at(moving, O) + at(rest, q))) == 10
# They do not when q-p is along u.
assert len(closure(at(rest, O) + at(moving, O) + at(rest, (1, 0, 0, 0)))) == 6


# ---- graded medium -------------------------------------------------------
x, y, z, t = sp.symbols("x y z t", real=True)
X = (x, y, z)
u = sp.Function("u")(*X)
c2 = 1 + x**2
lap = lambda f: sum(sp.diff(f, a, 2) for a in X)
div_form = lambda f: sum(sp.diff(c2 * sp.diff(f, a), a) for a in X)
# The author's operator has a first-order coefficient: a vector (2x,0,0) at each point.
first = sp.expand(div_form(u) - c2 * lap(u))
assert sp.simplify(first - 2 * x * sp.diff(u, x)) == 0 and first != 0
# Repair: c(x)^2 Laplacian has only an isotropic coefficient at every point ...
plain = lambda f: c2 * lap(f)
assert sp.expand(plain(u) - c2 * lap(u)) == 0
# ... and is not invariant under the full rotation group about (x0,y0,z0) for any point.
x0, y0, z0 = sp.symbols("x0 y0 z0", real=True)
def rot_derivative(a, b, a0, b0):  # derivative of c2 along the rotation in (a,b) about the point
    return sp.expand((a - a0) * sp.diff(c2, b) - (b - b0) * sp.diff(c2, a))
eqs = []
for a, b, a0, b0 in ((x, y, x0, y0), (x, z, x0, z0), (y, z, y0, z0)):
    eqs += sp.Poly(rot_derivative(a, b, a0, b0), *X).coeffs() if rot_derivative(a, b, a0, b0) != 0 else []
assert sp.solve(eqs, [x0, y0, z0], dict=True) == []


# ---- Galilean NLS with g(t) ----------------------------------------------
tt, xx, v, s = sp.symbols("tt xx v s", real=True)
g = sp.Function("g")
# Real form psi = R exp(iS): continuity and phase equations (hbar=m=1, one axis).
R = sp.Function("R")
S = sp.Function("S")
def residuals(amp, phase, coupling):
    cont = sp.diff(amp, tt) + sp.diff(amp, xx) * sp.diff(phase, xx) + amp * sp.diff(phase, xx, 2) / 2
    ham = (-sp.diff(phase, tt) * amp + sp.diff(amp, xx, 2) / 2
           - amp * sp.diff(phase, xx) ** 2 / 2 - coupling * amp**3)
    return cont, ham
# Boost covariance: residuals of the boosted pair equal the old ones at the shifted point.
a, b = sp.symbols("a b")
Rp = sp.exp(-(xx - a * tt) ** 2) * (1 + tt**2)        # arbitrary test fields
Sp = b * xx**2 * tt + xx
old = residuals(Rp, Sp, g(tt))
new = residuals(Rp.subs(xx, xx - v * tt), Sp.subs(xx, xx - v * tt) + v * xx - v**2 * tt / 2, g(tt))
for o, n in zip(old, new):
    assert sp.simplify(o.subs(xx, xx - v * tt) - n) == 0
# For g=exp(t) a time shift combined with amplitude rescaling IS a symmetry.
Rf = R(tt + s, xx)
Sf = S(tt + s, xx)
shifted = residuals(sp.exp(s / 2) * Rf, Sf, sp.exp(tt))
base = residuals(Rf, Sf, sp.exp(tt + s))
for n, o in zip(shifted, base):
    assert sp.simplify(n - sp.exp(s / 2) * o) == 0
# For g=1+t^2 no constant rescaling lam works: lam^2 g(t) = g(t+s) forces s=0.
lam2 = sp.symbols("lam2")
coeffs = sp.Poly(lam2 * (1 + tt**2) - (1 + (tt + s) ** 2), tt).coeffs()
assert sp.solve(coeffs, [lam2, s], dict=True) == [{lam2: 1, s: 0}]


# ---- flat Klein bottle x line --------------------------------------------
# Deck maps a(x,y)=(x+1,-y), b(x,y)=(x,y+3). A shift by d in y descends only if
# T a T^-1 = (x+1, -y+2d) is a deck map, i.e. 2d is a multiple of 3.
d = sp.symbols("d")
assert sp.expand((-(y - d) + d) - (-y)) == 2 * d
assert not (2 * sp.Rational(3, 4) / 3).is_integer
def sys2(yy):
    best = []
    for m, n in itertools.product(range(-8, 9), repeat=2):
        if (m, n) != (0, 0):
            dy = -(2 * yy + 3 * n) if m % 2 else 3 * n
            best.append(m * m + dy * dy)
    return min(best)
assert sys2(sp.S(0)) == 1 and sys2(sp.Rational(3, 4)) == sp.Rational(13, 4)


# ---- price: does HOM leave FR06? -----------------------------------------
ledger = json.loads(subprocess.check_output(['git', '-C', str(ROOT), 'show', 'dd8d213:reconstruction/premises.json']))
laws, prem = ledger["laws"], ledger["premises"]
def expand(case, skip=()):
    out = set()
    for key, (verdict, _) in laws[case]["verdicts"].items():
        if verdict == "REDUNDANT" or (case, key) in skip:
            continue
        src = prem[key].get("from")
        out |= expand(src, skip) if src else {key}
    return out
before = expand("FR06")
after = expand("FR06", skip={("FR06", "HOM")}) | {"ISE", "FLT"}
assert "HOM" in after                       # still inherited through BOO -> FR02
assert "ISO" in after                       # inherited, although ISE implies it
assert len(after) - len(before) == 2        # not +1 as entries are listed
assert len(after - {"ISO"}) - len(before) == 1  # +1 only if ISO is struck as implied
assert "HOM" in expand("FR12") and "ISO" not in expand("FR12")
assert "HOM" not in expand("FR12", skip={("FR12", "HOM")})
assert "HOM" not in expand("FR24", skip={("FR24", "HOM")})
assert "BOO" not in laws["FR24"]["verdicts"]  # boosts enter there only via FIN, ONE

# ---- second round --------------------------------------------------------
# Galilean pair r1'' = -k(t)(r1-r2) = -r2'': rotations about any uniformly moving
# point (w, x0) keep it, although x_w(t) depends on t.
r1 = sp.Matrix([sp.Function("a%d" % i)(tt) for i in range(3)])
r2 = sp.Matrix([sp.Function("b%d" % i)(tt) for i in range(3)])
k = 1 + tt**2
pair = lambda a1, a2: (a1.diff(tt, 2) + k * (a1 - a2), a2.diff(tt, 2) - k * (a1 - a2))
Rz = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5), 0], [sp.Rational(4, 5), sp.Rational(3, 5), 0], [0, 0, 1]])
xw = sp.Matrix(sp.symbols("x1:4")) + sp.Matrix(sp.symbols("w1:4")) * tt
image = pair(xw + Rz * (r1 - xw), xw + Rz * (r2 - xw))
for new_res, old_res in zip(image, pair(r1, r2)):
    assert sp.simplify(new_res - Rz * old_res) == sp.zeros(3, 1)

# Recount of the three cases, with and without the boost entry in FR24.
def traded(case, extra=frozenset()):
    return expand(case, skip={(case, "HOM")}) | {"ISE", "FLT"} | extra
assert (len(expand("FR06")), len(traded("FR06"))) == (14, 16)
assert (len(expand("FR12")), len(traded("FR12"))) == (6, 7)
assert (len(expand("FR24")), len(traded("FR24"))) == (12, 13)
boost = frozenset(expand("FR02"))
assert (len(expand("FR24") | boost), len(traded("FR24", boost))) == (17, 19)

# Span to group: the sum of four points of {(L-1)d} has full rank (d timelike, null,
# spacelike). Tangent vectors at L are G*(L d) for Lorentz generators G.
gens4 = list(rest)
for i in (1, 2, 3):
    m4 = sp.zeros(4)
    m4[0, i] = m4[i, 0] = 1
    gens4.append(m4)
for dv in (sp.Matrix([1, 0, 0, 0]), sp.Matrix([1, 1, 0, 0]), sp.Matrix([0, 1, 0, 0])):
    turn = sp.eye(4) + rest[0] + rest[0] ** 2  # quarter turn in (x,y)
    assert turn.T * eta * turn == eta
    cols = [G * L * dv for L in (sp.eye(4), B, turn) for G in gens4]
    assert sp.Matrix.hstack(*cols).rank() == 4

# Theorem 4 needs u != u': one observer on two parallel lines never meets itself
# but generates only dimension 6.
assert len(closure(at(rest, O) + at(rest, (0, 1, 0, 0)))) == 6

print("PASS R274 independent review checks")

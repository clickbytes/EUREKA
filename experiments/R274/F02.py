"""R274 F02: time and motion. Exact Lie closure in flat space-time."""
import sympy as sp
from common import affine, closure, rotations3

def lift(J):
    M = sp.zeros(4)
    M[1:, 1:] = J
    return M
rest = [lift(J) for J in rotations3()]  # observer u=(1,0,0,0), c=1
g, v = sp.Rational(5, 4), sp.Rational(3, 5)
B = sp.eye(4)
B[0, 0] = B[1, 1] = g
B[0, 1] = B[1, 0] = g * v
eta = sp.diag(-1, 1, 1, 1)
assert B.T * eta * B == eta
moving = [B * J * B.inv() for J in rest]
O = (0, 0, 0, 0)
at = lambda gens, p: [affine(J, p) for J in gens]
dim = lambda gens: len(closure(gens))

assert dim(rest) == 3
assert dim(rest + moving) == 6                                   # Lorentz at one event
events = [O, (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
one = [m for p in events for m in at(rest, p)]
full = closure(one)
assert len(full) == 6                                            # one observer, many events
assert all(m[0, k] == 0 for m in full for k in range(5))         # his time is preserved
assert dim(at(rest, O) + at(moving, O)) == 6                     # two observers, one event
for q in ((1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (2, 1, 0, 0)):  # timelike, spacelike, null
    assert dim(at(rest + moving, O) + at(rest + moving, q)) == 10
# Two worldlines: parallel, intersecting, skew.
assert dim(at(rest, O) + at(rest, (0, 1, 0, 0))) == 6
assert dim(at(rest, O) + at(moving, O)) == 6
assert dim(at(rest, O) + at(moving, (0, 0, 1, 0))) == 10

# Countermodels: g(u.x) for one observer, g((x-p)^2) for one event.
X = sp.Matrix(sp.symbols("t x y z"))
def lie(f, M):
    V = M[:4, :4] * X + M[:4, 4]
    return sp.expand(sum(sp.diff(f, X[i]) * V[i] for i in range(4)))
assert all(lie(X[0], m) == 0 for m in one)
s = (X.T * eta * X)[0]
assert all(lie(s, affine(J, O)) == 0 for J in rest + moving)
assert lie(s, affine(rest[0], (0, 1, 0, 0))) != 0                # control

# Galilean case K=0: every observer at every event still preserves t.
def gal(J, w, t0, x0):
    """x' = J (x - x0 - w (t - t0)); t' = 0. Variables (t,x,y,z,1)."""
    M = sp.zeros(5)
    M[1:4, 1:4] = J
    M[1:4, 0] = -J * sp.Matrix(w)
    M[1:4, 4] = -J * (sp.Matrix(x0) - sp.Matrix(w) * t0)
    return M
G = [gal(J, w, t0, x0) for J in rotations3()
     for w in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
     for t0, x0 in ((0, (0, 0, 0)), (1, (0, 0, 0)), (0, (1, 0, 0)))]
gc = closure(G)
assert len(gc) == 9                                              # rotations, boosts, space shifts
assert all(m[0, k] == 0 for m in gc for k in range(5))

# Galilean pair law r'' = -2 k(t) r: rotations keep it, no time shift does.
tt, sh = sp.symbols("tt sh", real=True)
rv = sp.Matrix([sp.Function(n)(tt) for n in ("r1", "r2", "r3")])
k = lambda a: 1 + a ** 2
res = lambda f: f.diff(tt, 2) + 2 * k(tt) * f
Rot = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5), 0], [sp.Rational(4, 5), sp.Rational(3, 5), 0], [0, 0, 1]])
assert sp.simplify(res(Rot * rv) - Rot * res(rv)) == sp.zeros(3, 1)
assert sp.solve(sp.Poly(k(tt + sh) - k(tt), tt).coeffs(), sh, dict=True) == [{sh: 0}]  # no shift but zero

# de Sitter, flat slicing: constant curvature, not flat.
t, H = sp.symbols("t H", positive=True)
c = [t] + list(sp.symbols("x y z"))
met = sp.diag(-1, *[sp.exp(2 * H * t)] * 3)
inv = met.inv()
Gam = [[[sum(inv[a, d] * (sp.diff(met[d, b], c[e]) + sp.diff(met[d, e], c[b]) - sp.diff(met[b, e], c[d]))
             for d in range(4)) / 2 for e in range(4)] for b in range(4)] for a in range(4)]
def Riem(a, b, e, d):
    return sp.simplify(sp.diff(Gam[a][b][d], c[e]) - sp.diff(Gam[a][b][e], c[d])
                       + sum(Gam[a][e][f] * Gam[f][b][d] - Gam[a][d][f] * Gam[f][b][e] for f in range(4)))
for a in range(4):
    for b in range(4):
        for e in range(4):
            for d in range(4):
                want = H ** 2 * (int(a == e) * met[b, d] - int(a == d) * met[b, e])
                assert sp.simplify(Riem(a, b, e, d) - want) == 0
assert Riem(0, 1, 0, 1) != 0
print("PASS R274 F02")

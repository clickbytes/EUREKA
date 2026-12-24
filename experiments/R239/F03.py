"""F03: invariant metrics, energy signs, and positive-energy models without identities."""
import itertools
import sympy as sp
from common import *

R4 = range(4)


def constants(n, brackets):
    """f[a,b,c] with [e_b, e_c] = f^a_{bc} e_a."""
    f = {}
    for (b, c), out in brackets.items():
        for a, v in out.items():
            f[a, b, c], f[a, c, b] = v, -v
    return f


def jacobi(n, f):
    g = lambda a, b, c: f.get((a, b, c), 0)
    return all(sum(g(x, a, b) * g(y, x, c) + g(x, b, c) * g(y, x, a) + g(x, c, a) * g(y, x, b)
                   for x in range(n)) == 0
               for a, b, c, y in itertools.product(range(n), repeat=4))


def invariant_forms(n, f):
    k = {}
    for i in range(n):
        for j in range(i, n):
            k[i, j] = k[j, i] = sp.Symbol("k%d%d" % (i, j))
    eqs = [sum(f.get((x, c, a), 0) * k[x, b] + f.get((x, c, b), 0) * k[a, x] for x in range(n))
           for a, b, c in itertools.product(range(n), repeat=3)]
    unk = sorted(set(k.values()), key=str)
    sol = sp.solve([e for e in eqs if e != 0], unk, dict=True)[0]
    return sp.Matrix(n, n, lambda i, j: sp.sympify(k[i, j]).subs(sol))


sl2 = constants(3, {(0, 1): {2: -1}, (1, 2): {0: 1}, (2, 0): {1: 1}})
su2 = constants(3, {(0, 1): {2: 1}, (1, 2): {0: 1}, (2, 0): {1: 1}})
aff = constants(2, {(0, 1): {1: 1}})
heis = constants(3, {(0, 1): {2: 1}})
nw = constants(4, {(0, 1): {2: 1}, (0, 2): {1: -1}, (1, 2): {3: 1}})   # J,P1,P2,T
for n, f in ((3, sl2), (3, su2), (2, aff), (3, heis), (4, nw)):
    check(jacobi(n, f), "Jacobi")

K = invariant_forms(3, su2)
check(K == K[0, 0] * sp.eye(3), "su(2) form")
K = invariant_forms(3, sl2)
check(K == K[0, 0] * sp.diag(1, 1, -1), "sl(2,R) form is indefinite")
for n, f in ((2, aff), (3, heis)):
    check(invariant_forms(n, f).det() == 0, "non-degenerate invariant form exists")
K = invariant_forms(4, nw)
check(K.det() != 0, "Nappi-Witten has a nondegenerate form")
w = K.subs({s: (1 if s.name == "k22" else 0) for s in K.free_symbols})
vals = w.eigenvals()
check(any(v < 0 for v in vals) and any(v > 0 for v in vals), "indefinite")
check(K[3, 3] == 0, "central null direction")

# Energy of one direction v with E=0: [v,v]=0, Gauss law holds, H = k(v,v) B^2/2.
x, y, s = sp.symbols("x y s", real=True)
pot = s * sp.exp(-x**2 - y**2)
Bz = sp.diff(pot, x)
norm = sp.integrate(sp.integrate(Bz**2, (x, -sp.oo, sp.oo)), (y, -sp.oo, sp.oo))
H = -sp.Rational(1, 2) * norm
check(norm.subs(s, 1) > 0 and H.subs(s, 10) < H.subs(s, 1) < 0, "unbounded witness")

# beta != 0: state pi = 0, pi_phi = b div a, energy density -b/2 (div a)^2
b, d = sp.symbols("b d", positive=True)
check(sp.expand((b * d)**2 / (2 * b) - (b * d) * d) == -b * d**2 / 2, "ghost witness")

# Legendre transform of -1/4 sum F^2 with ANY f^a_{bc} antisymmetric in bc.
N = 3
f = {}
for a in range(N):
    for p, q in itertools.combinations(range(N), 2):
        f[a, p, q] = sp.Symbol("f%d%d%d" % (a, p, q))
        f[a, q, p] = -f[a, p, q]
M = lambda name: sp.Matrix(N, 3, lambda a, i: sp.Symbol("%s%d%d" % (name, a, i)))
av, E, grad, phi = M("a"), M("E"), M("g"), sp.symbols("phi0:3")
# E^a_i = -adot - d_i phi + f phi a (A_0 = -phi, A^a_i = a^a_i)
quad = sp.Matrix(N, 3, lambda a, i: sum(f.get((a, p, q), 0) * phi[p] * av[q, i]
                                        for p in range(N) for q in range(N)))
adot = -E - grad + quad
pi = -E
L_E = sum(v**2 for v in E) / 2
Hden = sum(pi[k] * adot[k] for k in range(3 * N)) - L_E
target = sum(v**2 for v in E) / 2 - sum(pi[k] * grad[k] for k in range(3 * N)) \
    + sum(pi[k] * quad[k] for k in range(3 * N))
check(sp.expand(Hden - target) == 0, "H = pi^2/2 + B^2/2 + terms linear in phi")
check(all(sp.diff(target, p, q) == 0 for p in phi for q in phi), "phi must be a multiplier")

# Quartic model lambda/2 (|phi1 a2 - phi2 a1|^2 - |a1 x a2|^2), no cubic term.
l = sp.symbols("l", positive=True)
a1, a2, p1v = [sp.Matrix(sp.symbols(f"{n}0:3", real=True)) for n in ("u", "w", "P")]
p1, p2 = sp.symbols("p1 p2")
w_ = p1 * a2 - p2 * a1
mass = sp.Matrix([[a2.dot(a2), -a1.dot(a2)], [-a1.dot(a2), a1.dot(a1)]])
phiv = sp.Matrix([p1, p2])
check(sp.expand(w_.dot(w_) - (phiv.T * mass * phiv)[0]) == 0, "mass form")
check(sp.factor(mass.det() - a1.cross(a2).dot(a1.cross(a2))) == 0, "Gram determinant")
# H = pi^2/2 + B^2/2 + phi.div(pi) - l/2 phi M phi + l/2 |a1 x a2|^2 ; constraint div(pi)=l M phi
divpi = l * mass * phiv
on_shell = (phiv.T * divpi)[0] - l * (phiv.T * mass * phiv)[0] / 2
check(sp.expand(on_shell - l * w_.dot(w_) / 2) == 0, "energy is a sum of squares")
# control: with the opposite sign of l the term is negative
check(on_shell.subs(l, -1).subs({p1: 1, p2: 0, a2[0]: 1, a2[1]: 0, a2[2]: 0}) < 0, "control")

# sign convention of the Lorentz square
ETA_ = ETA
phi_, v = sp.symbols("q1 q2"), [sp.Matrix(sp.symbols(f"{n}0:3")) for n in ("m", "n")]
up = [[phi_[i]] + list(v[i]) for i in range(2)]
low = [[ETA_[m] * up[i][m] for m in R4] for i in range(2)]
W = lambda m, n: low[0][m] * low[1][n] - low[0][n] * low[1][m]
sq = contract2(W, W)
el = phi_[0] * v[1] - phi_[1] * v[0]
mg = v[0].cross(v[1])
check(sp.expand(-sq / 4 - (el.dot(el) - mg.dot(mg)) / 2) == 0, "quartic Lagrangian components")
print("PASS F03")

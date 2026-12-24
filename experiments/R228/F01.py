"""R228/F01: all Lorentz-covariant operators of order <= 2 on h_mn, and their divergence."""
import itertools

import sympy as sp

# 1. Index structures. Slots 0,1 = output (mn), 2,3 = derivatives, 4,5 = field; symmetric in each pair.
swaps = [dict(zip((0, 1), p)) for p in itertools.permutations((0, 1))]
group = []
for p, q, r in itertools.product([(0, 1), (1, 0)], [(2, 3), (3, 2)], [(4, 5), (5, 4)]):
    group.append(list(p) + list(q) + list(r))


def pairings(s):
    if not s:
        yield []
        return
    for j in range(1, len(s)):
        for rest in pairings(s[1:j] + s[j + 1:]):
            yield [(s[0], s[j])] + rest


orbits = set()
for pr in pairings(list(range(6))):
    orbits.add(frozenset(frozenset(frozenset((g[a], g[b])) for a, b in pr) for g in group))
assert len(orbits) == 5


def sign(seq):
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


# parity-odd: epsilon on four slots, eta on the other two; symmetrized sum vanishes
for four in itertools.combinations(range(6), 4):
    pair = [s for s in range(6) if s not in four]
    total = {}
    for g in group:
        img = [g[s] for s in four]
        key = (tuple(sorted(img)), frozenset(g[s] for s in pair))
        total[key] = total.get(key, 0) + sign(img)
    assert all(v == 0 for v in total.values()), four

# 2. Momentum space (d -> k). Lower-index k and h.
eta = sp.diag(-1, 1, 1, 1)
k = sp.Matrix(sp.symbols("k0:4"))
hs = {(i, j): sp.Symbol(f"h{i}{j}") for i in range(4) for j in range(i, 4)}
h = sp.Matrix(4, 4, lambda i, j: hs[min(i, j), max(i, j)])
ku = eta * k
k2 = (k.T * ku)[0]
a, b, c, d, e, m, n = sp.symbols("a b c d e m n")


def op(h, co):
    a, b, c, d, e, m, n = co
    tr = sum(eta[i, i] * h[i, i] for i in range(4))
    v = h * ku
    kk = (ku.T * h * ku)[0]
    return sp.Matrix(4, 4, lambda i, j: a * k2 * h[i, j] + b * (k[i] * v[j] + k[j] * v[i]) + c * k[i] * k[j] * tr
                     + d * eta[i, j] * k2 * tr + e * eta[i, j] * kk + m * h[i, j] + n * eta[i, j] * tr)


div = (op(h, (a, b, c, d, e, m, n)).T * ku)
eqs = []
for comp in div:
    eqs += sp.Poly(sp.expand(comp), *k, *hs.values()).coeffs()
# solve: the kernel has dimension 2 and equals the family below
al, be = sp.symbols("alpha beta")
family = {a: al, b: -al, c: be, d: -be, e: al, m: 0, n: 0}
M = sp.Matrix([[sp.diff(q, s) for s in (a, b, c, d, e, m, n)] for q in eqs])
assert len(M.nullspace()) == 2
assert all(sp.expand(q.subs(family)) == 0 for q in eqs)
fam = tuple(family[s] for s in (a, b, c, d, e, m, n))
# negative control: a wrong coefficient is not divergence-free
assert any(x != 0 for x in (op(h, (1, -1, 1, -1, 2, 0, 0)).T * ku).expand())

# 3. Gauge invariance forces beta = alpha
xi = sp.Matrix(sp.symbols("x0:4"))
gauge = k * xi.T + xi * k.T
g_eqs = []
for comp in op(gauge, fam):
    g_eqs += sp.Poly(sp.expand(comp), *k, *xi).coeffs()
assert sp.solve(g_eqs, [be], dict=True) == [{be: al}]

# 4. Self-adjointness (an action) also forces beta = alpha: compare the pairing both ways
q = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"q{min(i, j)}{max(i, j)}"))
pair = lambda u, v: sum(eta[i, i] * eta[j, j] * u[i, j] * v[i, j] for i in range(4) for j in range(4))
asym = sp.expand(pair(q, op(h, fam)) - pair(h, op(q, fam)))
assert asym.subs(be, al) == 0 and asym.subs({be: 2 * al}) != 0

# 5. beta != alpha: an arbitrary conformal function f solves the homogeneous equation (k^2 != 0)
f = sp.Symbol("f")
trace_needed = -2 * al * f / (be - al)
s = (trace_needed - 4 * f) / (2 * k2)
hom = f * eta + k * (s * k).T + (s * k) * k.T
assert all(sp.cancel(x) == 0 for x in op(hom, fam))
einstein = (al, -al, al, -al, al, 0, 0)
assert any(sp.cancel(x) != 0 for x in op(hom, einstein))   # its curvature is not zero

# 5b. Second-order obstruction. nabla^mu E_mn = 0 at second order needs, after integration,
# int d_n h^{rm} E1_rm[h] = 0 (any local E2 drops out). In momentum space that is symmetry of E1.
h_a, h_b = eta, k * k.T
asym2 = sp.factor(pair(h_a, op(h_b, fam)) - pair(h_b, op(h_a, fam)))
assert sp.expand(asym2 + 3 * (be - al) * k2**2) == 0
assert sp.expand(pair(h_a, op(h_b, einstein)) - pair(h_b, op(h_a, einstein))) == 0

# 6. Null momentum: two physical polarizations for alpha = beta
kn = {k[0]: 1, k[1]: 0, k[2]: 0, k[3]: 1}
rows = op(h, (1, -1, 1, -1, 1, 0, 0)).subs(kn)
A = sp.Matrix([[sp.diff(rows[i, j], v) for v in hs.values()] for (i, j) in hs])
kv = k.subs(kn)
gv = sp.Matrix([[sp.diff((kv * xi.T + xi * kv.T)[i, j], w) for w in xi] for (i, j) in hs])
assert 10 - A.rank() == 6 and gv.rank() == 4 and A * gv == sp.zeros(10, 4)

# 7. Massive (Fierz-Pauli) control: not identically divergence-free; conserved source gives gamma = 1/2
mm, rho = sp.symbols("mass rho", positive=True)
# Einstein part in momentum space has d -> i k, so the second-order part changes sign.
half = sp.Rational(1, 2)
fp = lambda u: (op(u, (half, -half, half, -half, half, 0, 0)) + op(u, (0, 0, 0, 0, 0, mm**2 / 2, -mm**2 / 2)))
kst = sp.Matrix([0, sp.Symbol("p1"), sp.Symbol("p2"), sp.Symbol("p3")])
sub = {k[i]: kst[i] for i in range(4)}
p2 = (kst.T * kst)[0]
T = sp.zeros(4)
T[0, 0] = rho
trT = -rho
sol_fp = 2 / (p2 + mm**2) * (T - sp.Rational(1, 3) * (eta + kst * kst.T / mm**2) * trT)
res = (fp(sol_fp).subs(sub) - T).applyfunc(sp.cancel)
assert res == sp.zeros(4), res
# Psi/Phi from the gauge-invariant part (the k k term is pure gauge)
phys = 2 / (p2 + mm**2) * (T - sp.Rational(1, 3) * eta * trT)
assert sp.simplify(phys[1, 1] / phys[0, 0]) == sp.Rational(1, 2)
massless = 2 / p2 * (T - sp.Rational(1, 2) * eta * trT)
assert sp.simplify(massless[1, 1] / massless[0, 0]) == 1
print("PASS F01")

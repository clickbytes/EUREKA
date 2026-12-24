"""R235 reviewer checks: exact, independent of the author's scripts."""
import itertools
from fractions import Fraction as Q
import sympy as sp

# --- F04: covariance is not needed for equal weights (step 1) ---------------
# F_b depends on rho_B only. With f_b(b)=1, f_b(b')=0 (certainty) and unknown
# record weights q_j, the ensembles (b,b',b') and its reorderings share rho_B.
q = sp.symbols("q0:3")
F = [sum(q[j] * int(j == pos) for j in range(3)) for pos in range(3)]
sol = sp.solve([F[0] - F[1], F[0] - F[2], sum(q) - 1], q, dict=True)
assert sol == [{x: sp.Rational(1, 3) for x in q}]

# --- F04: continuity is not needed (boundary from interior) -----------------
e = sp.symbols("e0:3")           # diagonal of an effect, any values
f_pure = sp.symbols("f")
chi, tau, half = sp.diag(1, 0, 0), sp.eye(3) / 3, sp.Rational(1, 2)
E = sp.diag(*e)
tr = lambda r: (E * r).trace()
rho = half * chi + half * tau
assert rho.det() != 0            # full rank
assert sp.solve(sp.Eq(tr(rho), half * f_pure + half * tr(tau)), f_pure) == [e[0]]

# --- CND countermodel that keeps certainty on merged records ----------------
EPS = Q(1, 4)                    # up to four parts

def rho_of(M, party):
    """Unnormalised reduced matrix of one party, amplitudes are Gaussian integers."""
    out = {}
    for k, z in M.items():
        for l, w in M.items():
            if k[:party] + k[party + 1:] == l[:party] + l[party + 1:]:
                re, im = out.get((k[party], l[party]), (0, 0))
                out[(k[party], l[party])] = (re + z[0]*w[0] + z[1]*w[1],
                                             im + z[1]*w[0] - z[0]*w[1])
    return out

def model(M, dims):
    """P(outcomes) = |M|^2 + sum over parties of a transfer between its outcomes."""
    N = sum(x*x + y*y for x, y in M.values())
    born = {k: Q(M.get(k, (0, 0))[0]**2 + M.get(k, (0, 0))[1]**2, N)
            for k in itertools.product(*map(range, dims))}
    P = dict(born)
    marg = []
    for X, d in enumerate(dims):
        r = rho_of(M, X)
        p = [sum(v for k, v in born.items() if k[X] == a) for a in range(d)]
        dev = [Q(0)] * d
        rest = list(itertools.product(*[range(n) for i, n in enumerate(dims) if i != X]))
        for a, c in itertools.combinations(range(d), 2):
            re, im = r.get((a, c), (0, 0))
            T = EPS * Q(re*re + im*im, N*N) * (p[a] - p[c])
            dev[a] += T
            dev[c] -= T
            cell = lambda x, b: b[:X] + (x,) + b[X:]
            m = {b: min(born[cell(a, b)], born[cell(c, b)]) for b in rest}
            S = sum(m.values())
            if T:
                assert S > 0
                for b in rest:
                    P[cell(a, b)] += T * m[b] / S
                    P[cell(c, b)] -= T * m[b] / S
        marg.append([p[a] + dev[a] for a in range(d)])
    return born, P, marg

def check(M, dims):
    born, P, marg = model(M, dims)
    assert sum(P.values()) == 1 and min(P.values()) >= 0
    assert all(P[k] == 0 for k in P if born[k] == 0)          # merged certainty
    assert all(P[k] >= (1 - len(dims)*EPS) * born[k] for k in P)
    for X, d in enumerate(dims):                              # no signalling
        assert [sum(v for k, v in P.items() if k[X] == a) for a in range(d)] == marg[X]
    return born, P, marg

def state(dims, seed):
    """Deterministic integer states with many zero amplitudes."""
    M = {}
    for i, k in enumerate(itertools.product(*map(range, dims))):
        v = (seed * (i + 3) * (i + 7)) % 11
        if v > 4:
            M[k] = (v - 4, (seed + i * i) % 3 - 1)
    return M

count = 0
for dims in [(2, 2), (2, 3), (3, 3), (4, 3), (2, 2, 2), (3, 2, 2), (2, 2, 2, 2)]:
    for seed in range(1, 11):
        M = state(dims, seed)
        if M:
            check(M, dims)
            count += 1
assert count > 50

# Alice's marginal ignores Bob's basis change (rational rotation 3/5, 4/5).
M = {(0, 0): (2, 0), (0, 1): (1, 1), (1, 0): (1, 0)}
rot = [[3, -4], [4, 3]]
MU = {(a, b): (sum(rot[b][c] * M.get((a, c), (0, 0))[0] for c in range(2)),
               sum(rot[b][c] * M.get((a, c), (0, 0))[1] for c in range(2)))
      for a in range(2) for b in range(2)}
assert check(M, (2, 2))[2][0] == check(MU, (2, 2))[2][0]

# Single system: not Born. Certainty on a basis state holds.
born, P, marg = check({(0, 0): (3, 0), (1, 0): (4, 0)}, (2, 1))
assert marg[0][0] != Q(9, 25) and sum(marg[0]) == 1
assert check({(1, 0): (1, 0)}, (2, 1))[2][0] == [0, 1]
# CND fails: joint != first marginal times the rule on the conditional state.
M = {(0, 0): (2, 0), (0, 1): (1, 0), (1, 0): (1, 0), (1, 1): (3, 0)}
born, P, marg = check(M, (2, 2))
cond = check({(b, 0): M[(0, b)] for b in range(2)}, (2, 1))[2][0]
assert P[(0, 0)] != marg[0][0] * cond[0]

# The author's product-of-marginals model breaks certainty on a merged record.
bell_product = {(a, b): Q(1, 4) for a in range(2) for b in range(2)}
assert bell_product[(0, 0)] + bell_product[(1, 1)] != 1

# --- Other items ------------------------------------------------------------
# F02: 'h odd about 1/2 and small' is not enough; h=eps(1-2c) breaks certainty.
c, eps = sp.symbols("c eps")
h = eps * (1 - 2*c)
assert sp.expand(h + h.subs(c, 1 - c)) == 0 and (c + h).subs(c, 1) == 1 - eps
# F02 trine.
g = lambda x: 3*x**2 - 2*x**3
assert sp.Rational(2, 3) * (g(1) + 2*g(sp.Rational(1, 4))) == sp.Rational(7, 8)
# F04 signalling state; the (-,1) amplitude is +1.
H = sp.Matrix([[1, 1], [1, -1]])
A = H * sp.Matrix([[1, 1], [1, 0]])
assert A == sp.Matrix([[2, 1], [0, 1]])
for p, want in ((2, sp.Rational(2, 3)), (4, sp.Rational(8, 9))):
    col = [sum(abs(A[i, j])**p for i in range(2)) for j in range(2)]
    assert col[0] / sum(col) == want
# --- Second round ------------------------------------------------------------
# "Every probability equal to 1" does not satisfy NSG: the marginal is a sum.
dA, dB = 2, 2
trivial = {(a, b): 1 for a in range(dA) for b in range(dB)}
assert sum(trivial[(0, b)] for b in range(dB)) == dB != 1
# NRM follows: on |a0>|chi>, CRT gives Q(a0)=1, CND gives P(a0,b)=P(b|chi),
# and NSG makes sum_b P(a0,b) equal to Q(a0).
x = sp.symbols("x0:3")            # unnormalised P(b|chi), any values
Qa0 = 1
sol = sp.solve(sp.Eq(sum(Qa0 * v for v in x), Qa0), x[0], dict=True)
assert sum(x).subs(sol[0]) == 1
# A constant offset in the count drops out of the three-path term.
f0 = sp.symbols("f0")
assert sum((-1)**(3 - k) * f0 for k in range(4)
           for _ in itertools.combinations(range(3), k)) == 0
print("PASS R235 review")

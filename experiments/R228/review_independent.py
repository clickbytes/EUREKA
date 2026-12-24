"""R228 independent review checks. Exact arithmetic (integers, a prime field, sympy). Run from any directory."""
import itertools
import random

import sympy as sp

P = 2**31 - 1
I = range(4)
random.seed(1)


def rank(M):
    M = [[v % P for v in r] for r in M]
    rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], P - 2, P)
        M[rk] = [v * inv % P for v in M[rk]]
        for i in range(rk + 1, len(M)):
            f = M[i][c]
            if f:
                M[i] = [(a - f * b) % P for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


# 1. Second order completion of F01's linear family.
# Identity nabla^mu E_mn = 0 at second order, g = delta + h (the signature does not enter the algebra):
#   d_m E2_mn = h_ml d_l E1_mn + Gamma^r_mm E1_rn + Gamma^r_mn E1_mr,
# E2 = any local Lorentz covariant symmetric term, quadratic in h, with two derivatives.
def pairings(s):
    if not s:
        yield []
        return
    for j in range(1, len(s)):
        for rest in pairings(s[1:j] + s[j + 1:]):
            yield [(s[0], s[j])] + rest


PR = list(pairings(list(range(8))))   # slots: h1(0,1) h2(2,3) derivative(4) derivative(5) output(6,7)
assert len(PR) == 105


def contract(pr, h1, h2, m1, m2):
    out = [[0] * 4 for _ in I]
    for vals in itertools.product(I, repeat=4):
        ix = [0] * 8
        for v, (a, b) in zip(vals, pr):
            ix[a] = ix[b] = v
        out[ix[6]][ix[7]] += h1[ix[0]][ix[1]] * h2[ix[2]][ix[3]] * m1[ix[4]] * m2[ix[5]]
    return out


def E1(h, k, al, ga):
    """alpha B[h] + gamma (dd - eta box) tr h, with d -> k."""
    k2 = sum(x * x for x in k)
    v = [sum(h[m][l] * k[l] for l in I) for m in I]
    tr = sum(h[i][i] for i in I)
    kk = sum(k[i] * v[i] for i in I)
    return [[al * (k2 * h[m][n] - k[m] * v[n] - k[n] * v[m] + k[m] * k[n] * tr + (m == n) * (kk - k2 * tr))
             + ga * (k[m] * k[n] - (m == n) * k2) * tr for n in I] for m in I]


def rhs(h1, h2, p, q, al, ga):
    """Twice the right side, field h1 with momentum p, h2 with momentum q."""
    E = E1(h2, q, al, ga)
    tr = sum(h1[i][i] for i in I)
    Gam = [2 * sum(p[m] * h1[r][m] for m in I) - p[r] * tr for r in I]
    out = []
    for n in I:
        s = 2 * sum(h1[m][l] * q[l] * E[m][n] for m in I for l in I)
        s += sum(Gam[r] * E[r][n] for r in I)
        s += sum((p[m] * h1[r][n] + p[n] * h1[r][m] - p[r] * h1[m][n]) * E[m][r] for m in I for r in I)
        out.append(s)
    return out


def rsym():
    m = [[0] * 4 for _ in I]
    for i in I:
        for j in range(i, 4):
            m[i][j] = m[j][i] = random.randint(-9, 9)
    return m


rows = []
for _ in range(40):
    h1, h2 = rsym(), rsym()
    p = [random.randint(-9, 9) for _ in I]
    q = [random.randint(-9, 9) for _ in I]
    tot = [p[i] + q[i] for i in I]
    cols = []
    for pr in PR:
        for kind in ("qq", "pq"):
            a = contract(pr, h1, h2, q if kind == "qq" else p, q)
            b = contract(pr, h2, h1, p if kind == "qq" else q, p)
            S = [[a[m][n] + a[n][m] + b[m][n] + b[n][m] for n in I] for m in I]
            cols.append([sum(tot[m] * S[m][n] for m in I) for n in I])
    src = []
    for al, ga in ((1, 0), (0, 1)):
        x, y = rhs(h1, h2, p, q, al, ga), rhs(h2, h1, q, p, al, ga)
        src.append([x[n] + y[n] for n in I])
    rows += [[c[n] for c in cols] + [src[0][n], src[1][n]] for n in I]

A = [r[:-2] for r in rows]
ra = rank(A)
assert ra == 28 and len(rows) > 4 * ra


def solvable(al, ga):
    return rank([r[:-2] + [al * r[-2] + ga * r[-1]] for r in rows]) == ra


assert solvable(1, 0)                      # positive control: the Einstein operator extends
assert not any(solvable(*c) for c in ((0, 1), (1, 1), (1, -1), (2, -1)))   # any gamma != 0 is obstructed
print("second order: only gamma = 0 extends")

# 2. Weak field with Lambda: exact de Sitter in isotropic radius has Psi = -Phi/2, not Psi = Phi.
L, rho = sp.symbols("Lambda rho", positive=True)
u = L * rho**2 / 12
r = rho / (1 + u)
assert sp.simplify(sp.diff(r, rho) ** 2 / (1 - L * r**2 / 3) - 1 / (1 + u) ** 2) == 0
assert sp.simplify(r**2 - rho**2 / (1 + u) ** 2) == 0
Phi = sp.series((1 - L * r**2 / 3 - 1) / 2, L, 0, 2).removeO()
Psi = sp.series((1 - 1 / (1 + u) ** 2) / 2, L, 0, 2).removeO()
assert sp.simplify(Phi + L * rho**2 / 6) == 0 and sp.simplify(Psi - L * rho**2 / 12) == 0
assert sp.simplify(Psi - Phi) != 0

# 3. F04 two-scalar model: trace of the metric equation plus phi times the phi equation.
w, nu, ph, R, T, dph, dch, box = sp.symbols("omega nu phi R T dphi2 dchi2 box")
trace = -ph * R - (8 * sp.pi * T - w * dph / ph - nu * ph * dch - 3 * box)
phi_eq = R + 2 * w * box / ph - w * dph / ph**2 - nu * dch
assert sp.expand(trace + ph * phi_eq - ((3 + 2 * w) * box - 8 * sp.pi * T)) == 0

# 4. Frozen ratio: one dust history forces only the number weighted sum of m_i' to vanish.
n1, n2, m1p, m2p, a, V = sp.symbols("n1 n2 m1p m2p a Vp")
cond = V + (n1 * m1p + n2 * m2p) / a**3
assert cond.subs({V: 0, n1: 1, n2: 1, m1p: 1, m2p: -1}) == 0     # both m_i' nonzero, every a

# 5. F05 arithmetic: a 5D circle without stabilisation reduces to Brans-Dicke omega = 0.
om = sp.Symbol("om")
assert ((1 + om) / (2 + om)).subs(om, 0) == sp.Rational(1, 2)
print("PASS R228 review")

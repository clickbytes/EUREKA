"""R259/F04: removal of premises, one exact model each."""
from itertools import product, permutations
from sympy import Matrix, Rational as R, symbols, simplify, zeros, eye, diag, log, exp, oo, integrate, cos, sin, expand

def sym(M):
    return M == M.T
def C(pi, P, fs, n=1):
    Pn = P**n
    N = len(pi)
    return Matrix(len(fs), len(fs), lambda i, j: sum(pi[x] * fs[j][x] * Pn[x, y] * fs[i][y]
                                                    for x in range(N) for y in range(N)))
d = lambda N, k: [int(x == k) for x in range(N)]

# TRS: doubly stochastic chain with no reversal at all.
P = Matrix([[3, 6, 3], [4, 5, 3], [5, 1, 6]]) / 12   # distinct diagonal entries
u = [R(1, 3)] * 3
for perm in permutations(range(3)):
    if all(perm[perm[i]] == i for i in range(3)):
        assert any(P[x, y] != P[perm[y], perm[x]] for x in range(3) for y in range(3))
assert not sym(C(u, P, [d(3, 0), d(3, 1)]))

# Basis: biased ring. Reflections reverse it, none keeps both delta_0 and delta_1.
p, q = R(2, 3), R(1, 3)
Pr = Matrix(3, 3, lambda i, j: p if j == (i + 1) % 3 else q if j == (i - 1) % 3 else 0)
revs = []
for c in range(3):
    th = [(c - x) % 3 for x in range(3)]
    assert all(Pr[x, y] == Pr[th[y], th[x]] for x in range(3) for y in range(3))
    revs.append(th)
assert all(not (th[0] == 0 and th[1] == 1) for th in revs)
f = [d(3, 0), d(3, 1)]
assert not sym(C(u, Pr, f))
# Second law holds for the three-state chain P: relative entropy to the uniform state falls.
rho = Matrix([[R(1, 2), R(1, 3), R(1, 6)]])
H = lambda r: sum(v * log(3 * v) for v in r)
for _ in range(4):
    new = rho * P
    assert (H(rho) - H(new)).evalf(40) > 0
    rho = new

# Deterministic reversible model: x in Z_N, velocity s.
def model(N, ws=(R(1, 2), R(1, 2)), px=None):
    st = list(product(range(N), (1, -1)))
    pi = [(R(1, N) if px is None else px[x]) * ws[0 if s == 1 else 1] for x, s in st]
    P = Matrix(2 * N, 2 * N, lambda i, j: int(st[j] == ((st[i][0] + st[i][1]) % N, st[i][1])))
    return st, pi, P
def stationary(pi, P):
    return Matrix([pi]) * P == Matrix([pi])

# REQ, evenness: stationary, reversal-odd weight.
st, pi, Pd = model(3, ws=(R(3, 4), R(1, 4)))
fx = [[int(x == k) for x, s in st] for k in (0, 1)]
assert stationary(pi, Pd) and not sym(C(pi, Pd, fx))
# REQ, stationarity: even weight that moves (N = 4; N = 3 is accidentally symmetric).
st, pi2, P4 = model(4, px=[R(2, 5), R(3, 10), R(1, 5), R(1, 10)])
f4 = [[int(x == k) for x, s in st] for k in (0, 1)]
assert not stationary(pi2, P4)
avg = lambda f, n: sum(pi2[z] * (P4**n * Matrix(f))[z] for z in range(8))
def cov(n):                                       # centred <a_i(x_n) a_j(x_0)>
    return C(pi2, P4, f4, n) - Matrix(2, 2, lambda i, j: avg(f4[i], n) * avg(f4[j], 0))
assert not sym(cov(1)) and not sym(cov(1) - cov(0))
assert avg(f4[0], 1) != avg(f4[0], 0)             # flux at lambda = 0

# LES: a start with the same mean displacements but a built-in current.
st, pi, Pd = model(3)
G = C(pi, eye(6), fx) - Matrix(2, 2, lambda i, j: R(1, 9))
h = [[(int(x == k) - R(1, 3)) * (1 + s) for x, s in st] for k in (0, 1)]
disp = Matrix(2, 2, lambda i, j: sum(pi[z] * fx[i][z] * h[j][z] for z in range(6)))
assert disp == G                                  # same delta alpha, same forces
flux = Matrix(2, 2, lambda i, j: sum(pi[z] * h[j][z] * (Pd[z, y] * fx[i][y]) for z in range(6) for y in range(6))
              - disp[i, j])
assert not sym(flux)
good = C(pi, Pd, fx) - C(pi, eye(6), fx)
assert sym(good)

# LRS: differential coefficients at finite force.
st, pi, Pd = model(4)
z1, z2 = symbols('z1 z2', positive=True)          # exp(lambda_i)
fx4 = [[int(x == k) for x, s in st] for k in (0, 1)]
weight = [pi[i] * (z1 if x == 0 else z2 if x == 1 else 1) for i, (x, s) in enumerate(st)]
Z = sum(weight)
Jf = [sum(weight[a] * (sum(Pd[a, b] * fx4[i][b] for b in range(8)) - fx4[i][a]) for a in range(8)) / Z
      for i in (0, 1)]
Jac = Matrix(2, 2, lambda i, j: (z1, z2)[j] * Jf[i].diff((z1, z2)[j]))
assert Jac.subs({z1: 1, z2: 1}) == Jac.subs({z1: 1, z2: 1}).T
J3 = Jac.subs({z1: 3, z2: 1})
assert J3 == Matrix([[-R(1, 3), R(5, 36)], [R(1, 6), -R(7, 36)]])

# Detailed balance iff symmetric for all pairs (ring: the indicator matrix is pi*P).
full = [d(3, k) for k in range(3)]
assert C(u, Pr, full) == (diag(*u) * Pr).T

# Steady entropy production elsewhere does not spoil a given pair.
Prev = Matrix([[2, 1, 1], [1, 2, 1], [1, 1, 2]]) / 4
from sympy.physics.quantum import TensorProduct
Pp = TensorProduct(Prev, Pr)
up = [R(1, 9)] * 9
fp = [[int(a // 3 == k) for a in range(9)] for k in (0, 1)]
assert sym(C(up, Pp, fp))
assert any(up[x] * Pp[x, y] != up[y] * Pp[y, x] for x in range(9) for y in range(9))

# Chiral active particle: correlations asymmetric, mobility mu*delta.
t = symbols('t', positive=True)
assert integrate(exp(-2 * t) * sin(3 * t), (t, 0, oo)) == R(3, 13)
v0, Dr, om = symbols('v0 D_r omega', positive=True)
Cvv = v0**2 / 2 * exp(-Dr * t) * Matrix([[cos(om * t), -sin(om * t)], [sin(om * t), cos(om * t)]])
assert not sym(Cvv)

# PAR with a mixed variable in the deterministic model.
st, pi, Pd = model(3)
mix = [[int(x == 0) for x, s in st], [int(x == 1) + s * int(x == 1) for x, s in st]]
assert not sym(C(pi, Pd, mix))
# RVS, state clause (N = 5) and span clause (biased ring of five).
a5 = [[int(x == 0) for x in range(5)], [int(x == 1) + 2 * int(x == 2) for x in range(5)]]
base = Matrix([[1, a5[0][x], a5[1][x]] for x in range(5)])
def keeps_span(th):
    return all(base.row_join(Matrix([f[th[x]] for x in range(5)])).rank() == base.rank() for f in a5)
P5 = Matrix(5, 5, lambda i, j: p if j == (i + 1) % 5 else q if j == (i - 1) % 5 else 0)
u5 = [R(1, 5)] * 5
invs = [t for t in permutations(range(5)) if all(t[t[i]] == i for i in range(5))]
rev = [t for t in invs if all(P5[x, y] == P5[t[y], t[x]] for x in range(5) for y in range(5))]
assert len(rev) == 5 and not any(keeps_span(t) for t in rev)
c5 = C(u5, P5, a5) - Matrix(2, 2, lambda i, j: sum(a5[i]) * sum(a5[j]) / R(25))
assert abs(c5[0, 1]) != abs(c5[1, 0])
st, pi5, T5 = model(5, ws=(R(3, 4), R(1, 4)))
f5 = [[a[x] for x, s in st] for a in a5]
assert stationary(pi5, T5) and not sym(C(pi5, T5, f5) - C(pi5, eye(10), f5))
assert not any(keeps_span([(c - x) % 5 for x in range(5)]) for c in range(5))  # sheet-keeping reversals

# A basis without single parity (ring of three): reciprocity holds with a matrix Theta.
Th = Matrix([[1, 0], [-1, -1]])
for n in (1, 2):
    cn = C(u, Pr, f, n) - Matrix([[1, 1], [1, 1]]) / 9
    assert cn == Th * cn.T * Th.T

# Equal times. CLO removed: symmetric chain, no closed law.
def cen(P_, fs, n):
    N = P_.rows
    return Matrix(2, 2, lambda i, j: sum(fs[j][x] * (P_**n)[x, y] * fs[i][y] for x in range(N) for y in range(N)) / N
                  - sum(fs[i]) * sum(fs[j]) / R(N * N))
S4 = Matrix([[5, 3, 1, 1], [3, 4, 2, 1], [1, 2, 4, 3], [1, 1, 3, 5]]) / 10
d4 = [d(4, 0), d(4, 1)]
G4 = cen(S4, d4, 0)
for n in range(3):
    inst = (cen(S4, d4, n + 1) - cen(S4, d4, n)) * cen(S4, d4, n).inv() * G4
    assert sym(inst) == (n == 0)
# SLO removed: closed law exactly for n >= 1, but a finite jump in the first step.
h = [Matrix(v) / 2 for v in ([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1])]
H4 = sum((m * v * v.T for m, v in zip((1, R(1, 2), R(1, 4), 0), h)), zeros(4))
assert all(e > 0 for e in H4) and H4 == H4.T
fh = [list(2 * (h[1] + h[3])), list(2 * (h[1] + h[2]))]
M4 = eye(2) - cen(H4, fh, 2) * cen(H4, fh, 1).inv()
for n in (1, 2, 3):
    assert cen(H4, fh, n + 1) - cen(H4, fh, n) == -M4 * cen(H4, fh, n)
Gh = cen(H4, fh, 0)
assert cen(H4, fh, 1) - Gh != -M4 * Gh and not sym(M4 * Gh) and sym(M4 * cen(H4, fh, 1))

# Thermal naming: fluctuations diag(1, 2), forces taken with the identity.
C0, Mr = diag(1, 2), Matrix([[2, R(1, 2)], [1, R(3, 2)]])
assert sym(Mr * C0) and not sym(Mr)

# FRC: force entering through N A instead of A, with a reciprocal chi_AA.
chi = Matrix([[1, 0], [0, 2]])
N = Matrix([[1, 1], [0, 1]])
assert sym(chi) and not sym(chi * N.T)
# ---- witnesses for the equal-time result B (closed law exact from n = 0, so SLO holds) ----
Q = P                                             # the chain with no reversal
def cov_n(P_, pi, fs, n):
    Pn = P_**n
    N = P_.rows
    m = [sum(pi[x] * f[x] for x in range(N)) for f in fs]
    return Matrix(len(fs), len(fs), lambda i, j: sum(pi[x] * fs[j][x] * Pn[x, y] * fs[i][y]
                  for x in range(N) for y in range(N)) - m[i] * m[j])
def closed_law(P_, pi, fs):
    A_ = cov_n(P_, pi, fs, 1) * cov_n(P_, pi, fs, 0).inv()
    assert all(cov_n(P_, pi, fs, n + 1) == A_ * cov_n(P_, pi, fs, n) for n in range(3))
    return eye(len(fs)) - A_                      # M
u3 = [R(1, 3)] * 3
d01 = [d(3, 0), d(3, 1)]
M3 = closed_law(Q, u3, d01)
assert not sym(M3 * cov_n(Q, u3, d01, 0))         # motion clause

# two sheets: the chain on s = +1, its time reverse on s = -1; theta swaps the sheets
two = diag(Q, Q.T)
assert all(two[a, b] == two[(b + 3) % 6, (a + 3) % 6] for a in range(6) for b in range(6))
# state clause: unequal weights, variables spanning all functions
wu = [R(1, 4)] * 3 + [R(1, 12)] * 3
all5 = [d(6, k) for k in range(5)]
Ms = closed_law(two, wu, all5)
Ls = Ms * cov_n(two, wu, all5, 0)
Th5 = Matrix([[int((k + 3) % 6 == j) - int((k + 3) % 6 == 5) for j in range(5)] for k in range(5)])
assert Ls != Th5 * Ls.T * Th5.T
we = [R(1, 6)] * 6
Le = closed_law(two, we, all5) * cov_n(two, we, all5, 0)
assert Le == Th5 * Le.T * Th5.T                   # control: equal weights
# span clause: equal weights, variables on one sheet only
one = [[int(a == k) - R(int(a < 3), 3) for a in range(6)] for k in (0, 1)]
Mo = closed_law(two, we, one)
Lo = Mo * cov_n(two, we, one, 0)
assert abs(Lo[0, 1]) != abs(Lo[1, 0])             # no choice of signs fits
base6 = Matrix([[1, one[0][a], one[1][a]] for a in range(6)])
swapped = Matrix([one[0][(a + 3) % 6] for a in range(6)])
assert base6.row_join(swapped).rank() > base6.rank()

# stationarity: 3-cycle x -> x+1, theta x -> -x, reference kept by theta but not stationary
S3 = Matrix([[5, 3, 2], [3, 5, 2], [2, 2, 6]]) / 10              # used below for linear order
cyc = Matrix(3, 3, lambda i, j: int(j == (i + 1) % 3))
ref = Matrix([R(1, 2), R(1, 4), R(1, 4)])
mir = [0, 2, 1]
assert all(cyc[x, y] == cyc[mir[y], mir[x]] for x in range(3) for y in range(3))
assert all(ref[mir[x]] == ref[x] for x in range(3)) and cyc.T * ref != ref
def Cr(n):
    m0 = [(ref.T * Matrix(f))[0] for f in d01]
    return Matrix(2, 2, lambda i, j: sum(ref[x] * (d01[j][x] - m0[j]) * (cyc**n * Matrix(d01[i]))[x]
                  for x in range(3)))
Ar = Cr(1) * Cr(0).inv()
assert all(Cr(n + 1) == Ar * Cr(n) for n in range(5))             # closed law from n = 0
assert any((ref.T * (cyc - eye(3)) * Matrix(f))[0] != 0 for f in d01)   # flux at zero force
# for chains the written reversal condition with theta keeping rho implies stationarity
M_S = closed_law(S3, u3, d01)
# linear order: the law is closed and linear, the force is not linear in alpha
p3 = Matrix([R(3, 5), R(1, 5), R(1, 5)])
Gp = Matrix(2, 2, lambda i, j: (p3[i] if i == j else 0) - p3[i] * p3[j])
assert not sym(M_S * Gp) and sym(M_S * cov_n(S3, u3, d01, 0))
# start: a non-LES start along eigenfunctions of the chain, same displacements
hh = [Matrix(v) / 2 for v in ([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1])]
V = (hh[1] + hh[3]).row_join(hh[1] + hh[2])
proj = V * (V.T * V).inv() * V.T
aB = [proj * hh[1], proj * hh[2]]
Gb = Matrix(2, 2, lambda i, j: (aB[i].T * aB[j])[0] / 4)
Cb = lambda n: Matrix(2, 2, lambda i, j: (aB[i].T * H4**n * hh[j + 1])[0] / 4)
Mb = eye(2) - Cb(1) * Cb(0).inv()
assert Cb(0) == Gb and all(Cb(n + 1) - Cb(n) == -Mb * Cb(n) for n in range(4))
assert not sym(Mb * Gb) and any(aB[0][x] != hh[1][x] for x in range(4))

# ---- witnesses for result C (forces in the Hamiltonian), chi = i Tr rho [A(t), B] ----
from sympy import I, sqrt
def chi(rho, Ev, X, Y):                           # t = pi/2, integer levels
    U = diag(*[(-I)**e for e in Ev])
    Xt = U.H * X * U
    return expand((rho * (I * (Xt * Y - Y * Xt))).trace())
A0 = Matrix([[1, 1, 0], [1, -1, 0], [0, 0, 0]])
B0 = Matrix([[0, I, 0], [-I, 1, 0], [0, 0, -1]])
r3 = diag(R(1, 2), R(1, 3), R(1, 6))
# No antiunitary that commutes with a nondegenerate H (or rho) keeps span{1, A, B}:
# the diagonals of 1, A, B are independent, and A_12 conj(B_12) is not real.
def no_reversal(X, Y):
    return (Matrix([[1, X[k, k], Y[k, k]] for k in range(3)]).det() != 0
            and expand(X[0, 1] * Y[1, 0] - Y[0, 1] * X[1, 0]) != 0)
# state clause: H = 0
assert no_reversal(A0, B0)
assert chi(r3, (0, 0, 0), A0, B0) != 0 and expand(chi(r3, (0, 0, 0), A0, B0) + chi(r3, (0, 0, 0), B0, A0)) == 0
# span clause: H = diag(0,2,3), rho = g(H). A0, B0 obey chi_AB = -chi_BA there, so use a
# pair for which no choice of signs fits.
assert expand(chi(r3, (0, 2, 3), A0, B0) + chi(r3, (0, 2, 3), B0, A0)) == 0
Ag = Matrix([[1, 1, 1], [1, -1, 0], [1, 0, 0]])
Bg = Matrix([[0, I, 1], [-I, 1, 0], [1, 0, -1]])
assert no_reversal(Ag, Bg)
assert chi(r3, (0, 2, 3), Ag, Bg) == -1 and chi(r3, (0, 2, 3), Bg, Ag) == R(-1, 3)
# motion clause: rho has two equal weights; theta0 = W K W^-1 keeps rho, A, B but not H
W = Matrix([[R(3, 5), R(4, 5) * I, 0], [R(4, 5) * I, R(3, 5), 0], [0, 0, 1]])
a_r = Matrix([[1, 1, 1], [1, -1, 0], [1, 0, 0]])
b_r = Matrix([[0, 1, 0], [1, 1, 1], [0, 1, -1]])
Aw, Bw = (W * a_r * W.H).applyfunc(expand), (W * b_r * W.H).applyfunc(expand)
rd = diag(R(3, 8), R(3, 8), R(1, 4))
assert (W.H * W).applyfunc(expand) == eye(3) and W * rd * W.H == rd
assert no_reversal(Aw, Bw)
assert expand(chi(rd, (0, 1, 3), Aw, Bw) - chi(rd, (0, 1, 3), Bw, Aw)) != 0
th0 = lambda X: (W * (W.H * X * W).conjugate() * W.H).applyfunc(expand)
assert th0(Aw) == Aw and th0(Bw) == Bw and th0(diag(0, 1, 3)) != diag(0, 1, 3)
# stationarity: rho real (kept by conjugation) but not stationary
rn = Matrix([[2, 1, 0], [1, 2, 1], [0, 1, 2]]) / 6
X_, Y_ = Matrix([[1, 1, 0], [1, 0, 0], [0, 0, 0]]), Matrix([[0, 0, 1], [0, 1, 1], [1, 1, 0]])
assert expand(chi(rn, (0, 2, 3), X_, Y_) - chi(rn, (0, 2, 3), Y_, X_)) != 0
# linear order: H = 0, rho = (1 + r sx)/2, A = sx, sz; second order in the impulse f
sx, sy, sz = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1)
fx_, fz_, rr = symbols('f_x f_z r', real=True)
F_ = fx_ * sx + fz_ * sz
rho0 = (eye(2) + rr * sx) / 2
com = lambda a, b: a * b - b * a
rho2 = rho0 + I * com(F_, rho0) - com(F_, com(F_, rho0)) / 2
obs = [expand((rho2 * o).trace()) for o in (sx, sz)]
jac2 = Matrix(2, 2, lambda i, j: obs[i].diff((fx_, fz_)[j]))
assert jac2.subs({fx_: 0, fz_: 0}) == zeros(2) and expand(jac2[0, 1] - jac2[1, 0]) != 0

# The review's qubit model for the state clause (H = 0, rho = (1+sy)/2, A = sx, sz) does
# satisfy the joint premise: theta' = R_z(pi) K keeps rho and maps sx -> -sx, sz -> sz.
thq = lambda X: sz * X.conjugate() * sz
assert thq(sx) == -sx and thq(sz) == sz and thq((eye(2) + sy) / 2) == (eye(2) + sy) / 2

print("ok F04")

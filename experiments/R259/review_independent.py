"""R259 independent review: exact checks. Imports no author code and reads no files."""
from itertools import permutations, product
from sympy import Matrix, Rational as R, I, expand, eye, zeros, diag, symbols, simplify, sqrt


def sym(M):
    return (M - M.T).applyfunc(simplify) == zeros(M.rows)


def corr(pi, P, fs, n):
    """Centred C_ij(n) = <a_i(n) a_j(0)> for a stationary chain."""
    Pn = P**n
    N = len(pi)
    mean = [sum(pi[x] * f[x] for x in range(N)) for f in fs]
    return Matrix(len(fs), len(fs), lambda i, j: sum(
        pi[x] * fs[j][x] * Pn[x, y] * fs[i][y] for x in range(N) for y in range(N))
        - mean[i] * mean[j])


def delta(N, k):
    return [int(x == k) for x in range(N)]


# 1. All premises of F01 hold, yet the matrix in J(t) = L X(t) (same time) is not symmetric.
P = Matrix([[5, 3, 1, 1], [3, 4, 2, 1], [1, 2, 4, 3], [1, 1, 3, 5]]) / 10
u = [R(1, 4)] * 4
assert P == P.T and all(sum(P.row(i)) == 1 for i in range(4))      # detailed balance
a = [delta(4, 0), delta(4, 1)]
G = corr(u, P, a, 0)
for n in range(3):
    step = corr(u, P, a, n + 1) - corr(u, P, a, n)
    assert sym(step)                                               # flux(n) per INITIAL force
    inst = step * corr(u, P, a, n).inv() * G                       # flux(n) per force at n
    assert sym(inst) == (n == 0)

# 2. Author's PAR countermodel (biased ring): the span of the variables has a parity basis,
#    and there the sign rule holds. Only the choice of basis fails.
p, q = R(2, 3), R(1, 3)
ring = Matrix(3, 3, lambda i, j: p if j == (i + 1) % 3 else q if j == (i - 1) % 3 else 0)
u3 = [R(1, 3)] * 3
th = [0, 2, 1]                                                     # x -> -x reverses it
assert all(ring[x, y] == ring[th[y], th[x]] for x in range(3) for y in range(3))
even, odd = delta(3, 0), [0, 1, -1]
assert [even[th[x]] for x in range(3)] == even and [odd[th[x]] for x in range(3)] == [-v for v in odd]
E = diag(1, -1)
for n in (1, 2):
    C = corr(u3, ring, [even, odd], n)
    assert C == E * C.T * E and C[0, 1] != 0
    assert not sym(corr(u3, ring, [delta(3, 0), delta(3, 1)], n))


# 3. A state-invariance countermodel that cannot be re-read as a parity failure.
def lattice(N, w_plus, w_minus):
    st = list(product(range(N), (1, -1)))
    pi = [(w_plus if s == 1 else w_minus) / N for x, s in st]
    T = Matrix(2 * N, 2 * N, lambda i, j: int(st[j] == ((st[i][0] + st[i][1]) % N, st[i][1])))
    return st, pi, T


st, pi, T = lattice(5, R(3, 4), R(1, 4))
f1 = [int(x == 0) for x, s in st]
f2 = [int(x == 1) + 2 * int(x == 2) for x, s in st]
assert Matrix([pi]) * T == Matrix([pi])
assert not sym(corr(pi, T, [f1, f2], 1) - corr(pi, T, [f1, f2], 0))
# Unequal sheet weights force theta(x,s) = (c_s - x, s). No choice keeps span{1, a1, a2}.
ax = [[int(x == 0) for x in range(5)], [int(x == 1) + 2 * int(x == 2) for x in range(5)]]
base = Matrix([[1, ax[0][x], ax[1][x]] for x in range(5)])
for c in range(5):
    refl = [Matrix([f[(c - x) % 5] for x in range(5)]) for f in ax]
    assert any(base.row_join(r).rank() > base.rank() for r in refl)

# 4. Reversal alone is empty for finite deterministic maps: each permutation is reversed by an
#    involution that keeps every cycle, hence also every stationary weight.
for n in range(1, 7):
    for perm in permutations(range(n)):
        inv = [perm.index(x) for x in range(n)]
        th_ = [None] * n
        for x0 in range(n):
            if th_[x0] is None:
                cyc = [x0]
                while perm[cyc[-1]] != x0:
                    cyc.append(perm[cyc[-1]])
                for k, x in enumerate(cyc):
                    th_[x] = cyc[-k % len(cyc)]
        assert all(th_[th_[x]] == x and th_[perm[th_[x]]] == inv[x] for x in range(n))
# Not so for chains: the author's TRS chain keeps theta = id for parity and state, only
# the reversal condition fails.
Q = Matrix([[3, 6, 3], [4, 5, 3], [5, 1, 6]]) / 12
assert all(any(Q[x, y] != Q[t[y], t[x]] for x in range(3) for y in range(3))
           for t in permutations(range(3)) if all(t[t[i]] == i for i in range(3)))
assert not sym(corr(u3, Q, [delta(3, 0), delta(3, 1)], 1))

# 5. Thermal state. Correlations reciprocal, but forces taken from a thermal entropy g
#    that is not the fluctuation matrix of the state give an unequal pair.
C0 = diag(1, 2)                      # actual fluctuations of a non-thermal reference
M = Matrix([[2, R(1, 2)], [1, R(3, 2)]])   # relaxation with M C0 symmetric (reversible)
g = eye(2)                           # thermodynamic formula, g != C0^-1
assert sym(M * C0) and not sym(M * g.inv())
assert sym(M * (C0.inv()).inv())      # with the fluctuation force -C0^-1 d(alpha): L = M C0

# 6. LRS model (N = 4, e^l1 = 3). It fails with X = -k lambda (exact entropy), but with the
#    force X = -k G^-1 d(alpha) that F01's CJF row declares it is exactly linear and symmetric.
st, pi, T = lattice(4, R(1, 2), R(1, 2))
fx = [[int(x == k) for x, s in st] for k in (0, 1)]
z1, z2 = symbols('z1 z2', positive=True)
w = [pi[i] * (z1 if x == 0 else z2 if x == 1 else 1) for i, (x, s) in enumerate(st)]
Z = sum(w)
alpha = [sum(w[i] * f[i] for i in range(8)) / Z for f in fx]
J = [sum(w[i] * ((T * Matrix(f))[i] - f[i]) for i in range(8)) / Z for f in fx]
at = {z1: 3, z2: 1}


def jac(v):
    return Matrix(2, 2, lambda i, j: ((z1, z2)[j] * v[i].diff((z1, z2)[j])).subs(at))


G = corr(pi, T, fx, 0)
assert not sym(jac(J))
assert not sym(jac(J))
assert sym(jac(J) * jac(alpha).inv() * G)            # dJ/dX with the declared force
K = corr(pi, T, fx, 1) - G
dal = Matrix(alpha) - Matrix([R(1, 4), R(1, 4)])
assert (Matrix(J) - K * G.inv() * dal).applyfunc(simplify) == zeros(2, 1)   # J = L X at any size
assert sym(K)

# 7. F02: a scalar times a congruence also keeps symmetry (it changes J.X).
a_, b_, d_ = symbols('a b d')
L = Matrix([[a_, b_], [b_, d_]])
Qm = Matrix([[2, 1], [1, 1]])
assert sym(7 * Qm.T.inv() * L * Qm.inv())
assert not sym(Matrix([[1, 0], [0, 2]]) * L)          # control

# 8. Scattering: unitarity gives T12 = T21 for two terminals, not for three.
S2 = Matrix([[R(3, 5), R(4, 5) * I], [R(4, 5), -R(3, 5) * I]])
assert (S2.H * S2 - eye(2)).applyfunc(simplify) == zeros(2)
assert simplify(abs(S2[0, 1])**2 - abs(S2[1, 0])**2) == 0
S3 = Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
assert S3.H * S3 == eye(3) and S3.multiply_elementwise(S3) != S3.T.multiply_elementwise(S3.T)

# 9. Tight coupling J2 = c J1 with a non-negative quadratic form forces B = c A.
x, y, A, B, c = symbols('x y A B c')
form = Matrix([[A, (B + c * A) / 2], [(B + c * A) / 2, c * B]])
assert (form.det() + (B - c * A)**2 / 4).expand() == 0


# 10. A Pearson correlation of two traces does not test equality of their size.
def pearson(u_, v_):
    n = len(u_)
    cu = [t - R(sum(u_), n) for t in u_]
    cv = [t - R(sum(v_), n) for t in v_]
    return sum(s * t for s, t in zip(cu, cv)) / sqrt(sum(s * s for s in cu) * sum(t * t for t in cv))


tr = [1, -2, 3, 0, 5]
assert simplify(pearson(tr, [10 * t + 4 for t in tr]) - 1) == 0
assert simplify(pearson(tr, tr[::-1]) - 1) != 0       # control

# 11. Own derivation, quantum mechanical route: chi_ij(t) = i<[A_i(t), A_j]>, two levels,
#     theta = complex conjugation, A = sx (even), sy (odd), H = sz, any weights.
sx, sy, sz = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1)
c2, s2, p0 = R(3, 5), R(4, 5), R(2, 3)
U = diag(c2 - I * s2 / 1, c2 + I * s2)                # exp(-i H t)
rho = diag(p0, 1 - p0)


def chi(X, Y):
    Xt = U.H * X * U
    return simplify(I * (rho * (Xt * Y - Y * Xt)).trace())


assert chi(sx, sy) != 0 and simplify(chi(sx, sy) + chi(sy, sx)) == 0


# ---------------- second round ----------------
from sympy import Rational, exp, log, zeros

# 12. A closed law down to t = 0 in smooth stationary dynamics. dC/dt(0) + its transpose = 0,
#     so M G is antisymmetric and G^-1-norm of d(alpha) is conserved: nothing relaxes.
g1, g2, m12 = symbols('g1 g2 m12', positive=True)
Gd = diag(g1, g2)
Md = Matrix([[0, m12], [-m12, 0]]) * Gd.inv()         # M = -V G^-1 with V antisymmetric
assert (Gd.inv() * Md + Md.T * Gd.inv()).applyfunc(simplify) == zeros(2)
# (dC_ii(0) = 0 alone is not enough: a damped oscillator has (M G)_xx = 0 and x relaxes.)
Mosc = Matrix([[0, -1], [1, 1]])
assert Mosc[0, 0] == 0 and all(complex(ev).real > 0 for ev in Mosc.eigenvals())

# 13. Equal times: identity L - L^T = D - D^T, and a fast mode that keeps a relative
#     asymmetry of order one however slow the closed law is.
eps_ = symbols('epsilon', positive=True)
h = [Matrix(v) / 2 for v in ([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1])]
V4 = (h[1] + h[3]).row_join(h[1] + h[2])


def Cn(n):
    ev = (1, 1 - eps_, 1 - 2 * eps_, 0)
    Pn = sum((ev[k]**n * h[k] * h[k].T for k in range(4)), zeros(4))
    return (V4.T * Pn * V4 / 4).applyfunc(simplify)


A1 = (Cn(2) * Cn(1).inv()).applyfunc(simplify)
assert (Cn(3) - A1 * Cn(2)).applyfunc(simplify) == zeros(2)            # closed for n >= 1
Ms = eye(2) - A1
Ls, Ds = Ms * Cn(0), Ms * (Cn(0) - Cn(1))
assert ((Ls - Ls.T) - (Ds - Ds.T)).applyfunc(simplify) == zeros(2)
assert simplify((Ls[0, 1] - Ls[1, 0]) / Ls[0, 0]) == Rational(1, 2)    # independent of epsilon

# 14. X = -k lambda is the derivative of the relative entropy (N = 4 marginal weights).
l1, l2 = symbols('l1 l2', real=True)
w_ = [exp(l1), exp(l2), 1, 1]
Zl = sum(w_)
pr = [v / Zl for v in w_]
S = -sum(v * log(4 * v) for v in pr)
for l in (l1, l2):
    gap = S.diff(l) + l1 * pr[0].diff(l) + l2 * pr[1].diff(l)
    assert simplify(gap) == 0

# 15. Withdrawn second-round witness (H = 0, rho = (1+sy)/2, A = sx, sz): it is not a
#     countermodel, since theta = sz K keeps rho and gives sx the odd sign.
rho_y = (eye(2) + sy) / 2


def chi0(X, Y):
    return simplify(I * (rho_y * (X * Y - Y * X)).trace())


def theta_z(X):
    return (sz * X.conjugate() * sz).applyfunc(simplify)


assert sz * sz.conjugate() == eye(2)                                  # theta squared = 1
assert theta_z(sx) == -sx and theta_z(sz) == sz and theta_z(rho_y) == rho_y
assert chi0(sx, sz) != 0 and simplify(chi0(sx, sz) + chi0(sz, sx)) == 0   # the Casimir rule

# 16. Panthi measurement in linear response with thermal contacts Hc: no reciprocity assumed.
#     TP: heat flow = K d + Pi I, I = (seebeck d - V)/R, d the drop across the TP.
K, Pi_, se, Res, Hc, DT = symbols('K Pi seebeck R Hc DeltaT', positive=True)
d_oc = DT / (1 + Hc * K)
Ksc = K + Pi_ * se / Res
d_sc = DT / (1 + Hc * Ksc)
Pi_meas = (Ksc * d_sc - K * d_oc) / (se * d_sc / Res)
se_meas = se * d_oc / DT
assert simplify(Pi_meas / se_meas - Pi_ / se) == 0
# Table I of the source (T, ratio, 95 % half width, in K).
table = [(32064, 32215, 200), (32564, 32557, 310), (33064, 33149, 240),
         (33064, 32996, 120), (34065, 34005, 50)]
devs = [abs(r - t) / t for t, r, _ in table]
assert round(100 * max(devs), 2) == 0.47 and round(100 * min(devs), 2) == 0.02
assert max(c / t for t, _, c in table) < 0.01


# 17. Result B (closed law): the motion-clause chain keeps it; the state- and span-clause
#     witnesses do not.
def closed(P_, fs, start=0):
    seq = [corr([R(1, P_.rows)] * P_.rows, P_, fs, n) for n in range(start, start + 4)]
    A_ = seq[1] * seq[0].inv()
    return all((seq[k + 1] - A_ * seq[k]).applyfunc(simplify) == zeros(2) for k in range(3))


assert closed(Q, [delta(3, 0), delta(3, 1)])
a5 = [[int(x == 0) for x in range(5)], [int(x == 1) + 2 * int(x == 2) for x in range(5)]]
ring5 = Matrix(5, 5, lambda i, j: p if j == (i + 1) % 5 else q if j == (i - 1) % 5 else 0)
assert not closed(ring5, a5)
st, pi, T = lattice(5, R(3, 4), R(1, 4))
f1 = [int(x == 0) for x, s in st]
f2 = [int(x == 1) + 2 * int(x == 2) for x, s in st]
seq = [corr(pi, T, [f1, f2], n) for n in range(4)]
A_ = seq[1] * seq[0].inv()
assert seq[2] != A_ * seq[1]


# ---------------- third check ----------------
# 18. State-clause witness under C: an antiunitary that keeps A and B exists (it reflects the
#     Bloch plane of their upper blocks), and it does not keep rho.
A3 = Matrix([[1, 1, 0], [1, -1, 0], [0, 0, 0]])
B3 = Matrix([[0, I, 0], [-I, 1, 0], [0, 0, -1]])
rho3 = diag(R(1, 2), R(1, 3), R(1, 6))
nsig = sx + sy / 2 - sz                       # normal of the plane, |n|^2 = 9/4
U3 = diag(R(2, 3) * nsig * sy, 1)


def theta3(X):
    return (U3 * X.conjugate() * U3.H).applyfunc(expand)


assert (U3.H * U3).applyfunc(expand) == eye(3)
assert (U3 * U3.conjugate()).applyfunc(expand) in (eye(3), diag(-1, -1, 1))
assert (U3 * U3.conjugate()).applyfunc(expand) == eye(3) or theta3(theta3(A3)) == A3
assert theta3(A3) == A3 and theta3(B3) == B3 and theta3(rho3) != rho3


def chiH(rho, levels, X, Y):
    Ut = diag(*[(-I)**e for e in levels])
    Xt = Ut.H * X * Ut
    return expand((rho * (I * (Xt * Y - Y * Xt))).trace())


# Span clause under C, author's witness (H = diag(0,2,3)): chi_AB = -chi_BA also away from
# t = pi/2, so signs (+,-) fit the numbers; only the symmetric form fails.
z_ = R(3, 5) - I * R(4, 5)                    # exp(-i t) with cos t = 3/5


def chiz(levels, X, Y, at):
    Ut = diag(*[expand(at**e) for e in levels])
    Xt = Ut.H * X * Ut
    return expand((rho3 * (I * (Xt * Y - Y * Xt))).trace())


for at in (-I, z_):
    assert chiz((0, 2, 3), A3, B3, at) != 0
    assert chiz((0, 2, 3), A3, B3, at) + chiz((0, 2, 3), B3, A3, at) == 0
# A span-clause witness that no choice of signs fits.
Ag = Matrix([[1, 1, 1], [1, -1, 0], [1, 0, 0]])
Bg = Matrix([[0, I, 1], [-I, 1, 0], [1, 0, -1]])
assert Matrix([[1, Ag[k, k], Bg[k, k]] for k in range(3)]).det() != 0      # signs forced +
assert expand(Ag[0, 1] * Bg[1, 0] - Bg[0, 1] * Ag[1, 0]) != 0              # and impossible
assert chiz((0, 2, 3), Ag, Bg, -I) == -1 and chiz((0, 2, 3), Bg, Ag, -I) == R(-1, 3)

# 19. Stationarity under B. With the Markov reversal condition written with rho0 and theta
#     keeping rho0, summing over x gives rho0 P = rho0: stationarity follows. The author's
#     relaxing-reference chain therefore fails that written condition.
S3c = Matrix([[5, 3, 2], [3, 5, 2], [2, 2, 6]]) / 10
pref = [R(1, 2), R(1, 3), R(1, 6)]
assert any(pref[x] * S3c[x, y] != pref[y] * S3c[y, x] for x in range(3) for y in range(3))
# A deterministic repair: 3-cycle, theta x -> -x, reference (1/2,1/4,1/4), all functions.
shift = Matrix(3, 3, lambda i, j: int(j == (i + 1) % 3))
mir = [0, 2, 1]
ref = Matrix([R(1, 2), R(1, 4), R(1, 4)])
assert all(shift[x, y] == shift[mir[y], mir[x]] for x in range(3) for y in range(3))
assert all(ref[mir[x]] == ref[x] for x in range(3)) and shift.T * ref != ref
vec = [Matrix(delta(3, 0)), Matrix(delta(3, 1))]


def Cr(n):
    mean0 = [(ref.T * f)[0] for f in vec]
    q_ = [Matrix([ref[x] * (vec[j][x] - mean0[j]) for x in range(3)]) for j in range(2)]
    return Matrix(2, 2, lambda i, j: (q_[j].T * shift**n * vec[i])[0])


Ar = Cr(1) * Cr(0).inv()
assert all(Cr(n + 1) == Ar * Cr(n) for n in range(5))                 # closed from n = 0
assert any((ref.T * (shift - eye(3)) * f)[0] != 0 for f in vec)       # flux at zero force

# 20. Two-sheet state witness: the written Markov condition holds with the unequal weights.
P3 = Matrix([[3, 6, 3], [4, 5, 3], [5, 1, 6]]) / 12
two = diag(P3, P3.T)
wu = [R(1, 4)] * 3 + [R(1, 12)] * 3
assert all(wu[a] * two[a, b] == wu[b] * two[(b + 3) % 6, (a + 3) % 6]
           for a in range(6) for b in range(6))

print("PASS R259 review")

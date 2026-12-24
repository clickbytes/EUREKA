"""Independent exact checks for the R285 review. No author code, no register."""
import sympy as sp

R = sp.Rational
I2 = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])


def zero(M):
    return sp.simplify(M).is_zero_matrix


def ch(kraus, rho):
    return sum((K * rho * K.H for K in kraus), sp.zeros(kraus[0].rows))


def trans(kraus):
    n = kraus[0].rows
    return sp.Matrix(n, n, lambda m, k: sp.simplify(sum(K[m, k] * sp.conjugate(K[m, k]) for K in kraus)))


def weights(q, E):
    z = sum(q**e for e in E)
    return [q**e / z for e in E], z


def avg(q, p, T, E0, E1):
    return sp.simplify(sum(p[n] * T[m, n] * q**(E1[m] - E0[n]) for n in range(len(p)) for m in range(len(E1))))


def work(p, T, E0, E1):
    return sp.simplify(sum(p[n] * T[m, n] * (E1[m] - E0[n]) for n in range(len(p)) for m in range(len(E1))))


def perm(s):
    return sp.Matrix(len(s), len(s), lambda m, n: int(s[n] == m))


q = R(1, 3)
p, z = weights(q, [0, 1])
reset = [sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[0, 1], [0, 0]])]

# 1. master formula; beta = 0 (q = 1) makes the equality hold for every map and start
for e1 in ([0, 1], [0, 4]):
    A = sp.diag(*[q**e for e in e1])
    assert avg(q, p, trans(reset), [0, 1], e1) == (A * ch(reset, I2)).trace() / z
    assert avg(sp.Integer(1), [R(9, 10), R(1, 10)], trans(reset), [0, 1], e1) == 1  # "for every H1" says nothing at beta = 0
assert not zero(ch(reset, I2) - I2)

# 2. closed quantum evolution is unital automatically; the reset is not such an evolution
a, b, c = sp.symbols("a b c", real=True)
U = sp.Matrix([[sp.cos(a), -sp.sin(a) * sp.exp(sp.I * b)],
               [sp.sin(a) * sp.exp(sp.I * c), sp.cos(a) * sp.exp(sp.I * (b + c))]])
assert zero(U * U.H - I2)
# one pure output for both inputs: two orthogonal states merge, impossible for a unitary
assert ch(reset, sp.diag(1, 0)) == ch(reset, sp.diag(0, 1))

# 3. dephasing in the energy basis: unital, not unitary, moves no energy
deph = [sp.diag(1, 0), sp.diag(0, 1)]
r11, r22 = sp.symbols("r11 r22")
r12 = sp.symbols("r12")
rho = sp.Matrix([[r11, r12], [sp.conjugate(r12), r22]])
H = sp.diag(0, 1)
assert zero(ch(deph, I2) - I2) and (H * (ch(deph, rho) - rho)).trace() == 0
assert not zero(ch(deph, rho) - rho)  # negative control: the map does act

# 4. F04 start countermodel: each single swap gives average 1 at some beta > 0
pp = [R(1, 2), R(3, 10), R(1, 5)]
E = [0, 1, 2]
for s, x in (((1, 0, 2), R(5, 3)), ((0, 2, 1), R(3, 2)), ((2, 1, 0), sp.sqrt(R(5, 2)))):
    assert x > 1  # x = exp(beta), so beta > 0
    assert avg(1 / x, pp, trans([perm(s)]), E, E) == 1
assert avg(R(3, 5), pp, trans([perm((0, 2, 1))]), E, E) != 1  # negative control: the other swap

# 5. one constant piece on a qubit, H1 along sigma_y: reversed protocol fails
V = (I2 - sp.I * X) / sp.sqrt(2)               # exp(-i pi/4 sigma_x), real symmetric generator
h0 = [sp.Matrix([1, 0]), sp.Matrix([0, 1])]    # H0 eigenbasis
h1 = [sp.Matrix([1, sp.I]) / sp.sqrt(2), sp.Matrix([1, -sp.I]) / sp.sqrt(2)]
assert zero(Y * h1[0] - h1[0]) and zero(Y * h1[1] + h1[1])
prob = lambda bra, ket: sp.simplify(abs((bra.H * V * ket)[0])**2)
fwd = [prob(h1[m], h0[n]) for m in range(2) for n in range(2)]
rev = [prob(h0[n], h1[m]) for m in range(2) for n in range(2)]  # same V: one piece reversed
assert fwd != rev and sorted(fwd) == [0, 0, 1, 1]

# 6. bath route: a step that does not keep the thermal weight breaks the equality
levels = [[0, 1], [0, 2], [0, 3]]
p0, z0 = weights(q, levels[0])
_, z2 = weights(q, levels[2])
K = sp.Matrix([[1, 1], [0, 0]])                # reset, K[y, x]
val = 0
for x0 in range(2):
    for x1 in range(2):
        W = (levels[1][x0] - levels[0][x0]) + (levels[2][x1] - levels[1][x1])
        val += p0[x0] * K[x1, x0] * q**W
assert val != z2 / z0
pi1, _ = weights(q, levels[1])
assert K * sp.Matrix(pi1) != sp.Matrix(pi1)    # this is exactly the missing premise

# 7. same kernels in reverse without detailed balance: two-way relation fails
S = [[0, 0, 0], [0, 1, 2], [0, 0, 0]]          # switch on, one step, switch off
u = [R(1, 3)] * 3
w1, _ = weights(q, S[1])
eps = min(w1) / 2                               # biased cycle that keeps the weight w1
T = sp.zeros(3)
for x in range(3):
    T[(x + 1) % 3, x] = eps / w1[x]
    T[x, x] = 1 - eps / w1[x]
assert T * sp.Matrix(w1) == sp.Matrix(w1) and T != sp.Matrix(3, 3, lambda x, y: w1[x] * T[y, x] / w1[y])


def bath_dist(start, ker):
    """Work S1[x0] - S1[x1]; the protocol is symmetric, so forward and reverse share it."""
    out = {}
    for x0 in range(3):
        for x1 in range(3):
            w = S[1][x0] - S[1][x1]
            out[w] = out.get(w, 0) + start[x0] * ker[x1, x0]
    return out


Khat = sp.Matrix(3, 3, lambda x, y: w1[x] * T[y, x] / w1[y])
F, good, bad = bath_dist(u, T), bath_dist(u, Khat), bath_dist(u, T)
assert all(F[w] == q**(-w) * good.get(-w, 0) for w in F)
assert not all(F[w] == q**(-w) * bad.get(-w, 0) for w in F)

# 8. declared thermal end, forward run WITH its first reading: <W> exceeds dF
qq = R(1, 2)                                    # exp(-beta)
E0, E1 = [0, 1], [0, 10]
r, z1 = weights(qq, E1)
Hd = sp.Matrix([[1, -1], [1, 1]]) / sp.sqrt(2)
Th = trans([Hd])
start = list(Th.T * sp.Matrix(r))               # populations of U^dagger rho_1 U
W = work(start, Th, E0, E1)
_, z0b = weights(qq, E0)
dF = -sp.log(z1 / z0b) / sp.log(1 / qq)
assert W == R(9, 2) and sp.N(W - dF) > 3
# the unread mean energy does obey the claimed sign
rho_i = Hd.H * sp.diag(*r) * Hd
unread = sp.simplify((sp.diag(*E1) * sp.diag(*r)).trace() - (sp.diag(*E0) * rho_i).trace())
assert sp.N(unread - dF) < 0

# 9. converse for the start, rederived: one non-scalar final H, all swaps and a rotation
x = sp.symbols("x0:3")
Ev = [0, 0, 1]                                  # a degenerate start level
A = sp.diag(1, q, q**2)
zE = sum(q**e for e in Ev)
D = sp.diag(*[x[n] * q**(-Ev[n]) for n in range(3)])
eqs = []
for s in ((0, 1, 2), (1, 0, 2), (0, 2, 1), (2, 1, 0)):
    P = perm(s)
    eqs.append((A * P * D * P.T).trace() - A.trace() / zE)
sol = sp.solve(eqs, x, dict=True)
assert sol == [{x[n]: q**Ev[n] / zE for n in range(3)}]

# 10. feedback: the unread map of the whole procedure is the reset, so it is not unital
fb = [sp.diag(1, 0), X * sp.diag(0, 1)]
assert zero(ch(fb, I2) - sp.diag(2, 0))

# 11. reverse by the adjoint for a unital non-unitary map
c35, s45 = R(3, 5), R(4, 5)
rot = sp.Matrix([[c35, -s45], [s45, c35]])
mix = [sp.sqrt(R(1, 4)) * rot, sp.sqrt(R(3, 4)) * X]
assert trans([K_.H for K_ in mix]) == trans(mix).T
assert not zero(sum((K_ * K_.H for K_ in reset), sp.zeros(2)) - I2)  # reset adjoint loses trace

# 12. second round: the piece is real (time-reversal symmetric), H1 is not, and the two-way relation fails
assert V.T == V                                 # exp(-i pi/4 sigma_x): complex conjugation reverses it
assert sp.diag(1, -1).conjugate() == sp.diag(1, -1) and Y.conjugate() != Y
pF = [R(1, 1) / (1 + q), q / (1 + q)]           # both ends have levels (0, 1), so dF = 0
PF = {w: sum(pF[n] * prob(h1[m], h0[n]) for n in range(2) for m in range(2) if m - n == w) for w in (-1, 0, 1)}
PR = {w: sum(pF[m] * prob(h0[n], h1[m]) for n in range(2) for m in range(2) if n - m == w) for w in (-1, 0, 1)}
assert any(sp.simplify(PF[w] - q**(-w) * PR[-w]) != 0 for w in PF)

print("R285 review PASS: independent exact checks")

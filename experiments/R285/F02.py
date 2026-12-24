"""F02: the two-way relation; inverse evolution against the same protocol run backwards."""
from common import *

q = R(2, 5)
E0, E1 = [0, 1, 3], [0, 2, 7]
p, r = thermal(q, E0), thermal(q, E1)
ratio = lambda w: q**(-w) * Z(q, E1) / Z(q, E0)  # exp(beta(w - dF))


def two_way(T, TR):
    PF, PR = dist(p, T, E0, E1), dist(r, TR, E1, E0)
    return set(PF) == {-w for w in PR} and all(sp.simplify(PF[w] - ratio(w) * PR[-w]) == 0 for w in PF)


mix = [sp.sqrt(R(1, 4)) * rot(3, 0, 2), sp.sqrt(R(3, 4)) * rot(3, 0, 1) * rot(3, 1, 2)]
for kraus in ([rot(3, 1, 2) * rot(3, 0, 1)], [perm((1, 2, 0))], mix):
    assert two_way(trans(kraus), trans([K.H for K in kraus]))  # reverse = adjoint map

# the cycle 0->1->2->0 is exp(-iH) with a Hermitian, complex H
w = sp.exp(2 * sp.pi * sp.I / 3)
F = sp.Matrix(3, 3, lambda j, k: w**(j * k)) / sp.sqrt(3)
C = perm((1, 2, 0))
lam = [0, 2 * sp.pi / 3, -2 * sp.pi / 3]
U = F * diag([sp.exp(-sp.I * a) for a in lam]) * F.H
assert all(sp.simplify(sp.expand_complex(x)) == 0 for x in (U - C))
Hc = F * diag(lam) * F.H
assert all(sp.simplify(sp.expand_complex(x)) == 0 for x in (Hc - Hc.H))
assert any(sp.simplify(sp.expand_complex(x)) != 0 for x in (Hc - Hc.conjugate()))
# negative control: same protocol backwards is C again (one piece) and the relation fails
assert not two_way(trans([C]), trans([C]))
E = [0, 1, 2]
PF = dist(thermal(q, E), trans([C]), E, E)
assert PF[1] > 0 and -1 not in PF
# field reversed (H -> conj H) gives the inverse cycle
assert two_way(trans([C]), trans([C.T]))
UB = F.conjugate() * diag([sp.exp(-sp.I * a) for a in lam]) * F.T
assert all(sp.simplify(sp.expand_complex(x)) == 0 for x in (UB - C.T))

# real symmetric pieces: reversed order is the transpose, and the relation holds
A, B = sp.Matrix([[R(3, 5), R(4, 5), 0], [R(4, 5), -R(3, 5), 0], [0, 0, 1]]), sp.diag(1, sp.I, -1)
assert A.T == A and B.T == B
assert two_way(trans([B * A]), trans([A * B]))

# two levels: every unitary has a symmetric transition matrix
a, b, c = sp.symbols("a b c", real=True)
U2 = sp.Matrix([[sp.cos(a), -sp.sin(a) * sp.exp(sp.I * b)], [sp.sin(a) * sp.exp(sp.I * c), sp.cos(a) * sp.exp(sp.I * (b + c))]])
assert sp.simplify(U2.H * U2) == sp.eye(2)
assert sp.simplify(U2[0, 1] * sp.conjugate(U2[0, 1]) - U2[1, 0] * sp.conjugate(U2[1, 0])) == 0

# two pieces on a qubit: the reversed order has other transition probabilities
c, s = R(3, 5), R(4, 5)
sx, sy, sz = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)
e1 = c * sp.eye(2) - sp.I * s * sx
e2 = c * sp.eye(2) - sp.I * s * (R(3, 5) * sy + R(4, 5) * sz)
assert all(sp.simplify(e.H * e - sp.eye(2)).is_zero_matrix for e in (e1, e2))
assert trans([e2 * e1])[1, 0] != trans([e1 * e2])[0, 1]

# bath contact without detailed balance: a biased cycle keeps the uniform weight of equal energies
K = sp.Matrix([[R(1, 5), R(1, 10), R(7, 10)], [R(7, 10), R(1, 5), R(1, 10)], [R(1, 10), R(7, 10), R(1, 5)]])
pi = sp.Matrix([R(1, 3)] * 3)
assert K * pi == pi and K != K.T
Khat = sp.Matrix(3, 3, lambda x, y: pi[x] * K[y, x] / pi[y])
assert Khat == K.T and all(sum(Khat[:, j]) == 1 for j in range(3))
# the same kernels in reverse without detailed balance: switch on, biased step, switch off
S1 = [0, 1, 2]
w1 = thermal(q, S1)
eps = min(w1) / 2
T = sp.zeros(3)
for x in range(3):
    T[(x + 1) % 3, x] = eps / w1[x]
    T[x, x] = 1 - eps / w1[x]
Th = sp.Matrix(3, 3, lambda x, y: w1[x] * T[y, x] / w1[y])
assert T * sp.Matrix(w1) == sp.Matrix(w1) and T != Th


def bath(ker):
    out = {}
    for x0 in range(3):
        for x1 in range(3):
            v = S1[x0] - S1[x1]
            out[v] = out.get(v, 0) + R(1, 3) * ker[x1, x0]
    return out


Pf, good, bad = bath(T), bath(Th), bath(T)
assert all(Pf[v] == q**(-v) * good.get(-v, 0) for v in Pf)  # dF = 0
assert not all(Pf[v] == q**(-v) * bad.get(-v, 0) for v in Pf)
print("F02 PASS")

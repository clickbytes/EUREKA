"""F01: the equality, its exact condition, classical and bath-contact forms, strong coupling."""
from common import *

q = R(2, 3)
E0, E1 = [0, 1, 3], [0, 2, 2]  # a degenerate final level is included
target = Z(q, E1) / Z(q, E0)
p = thermal(q, E0)

# unitaries (fast, arbitrary) and a unital non-unitary map (dephasing mixture)
for U in swaps_and_perms(3) + [rot(3, 0, 1), rot(3, 1, 2) * rot(3, 0, 1)]:
    assert mean_exp(q, p, trans([U]), E0, E1) == target
mix = [sp.sqrt(R(1, 4)) * rot(3, 0, 2), sp.sqrt(R(3, 4)) * perm((1, 2, 0))]
assert is_tp(mix) and channel(mix, sp.eye(3)).equals(sp.eye(3))
assert mean_exp(q, p, trans(mix), E0, E1) == target

# master formula <exp(-bW)> = tr[exp(-bH1) Phi(1)]/Z0 for a non-unital map
reset = [sp.Matrix(3, 3, lambda i, j: int(i == 0 and j == k)) for k in range(3)]
assert is_tp(reset)
A = diag([q**e for e in E1])
assert mean_exp(q, p, trans(reset), E0, E1) == (A * channel(reset, sp.eye(3))).trace() / Z(q, E0)
assert mean_exp(q, p, trans(reset), E0, E1) != target  # negative control

# unital is sufficient, not necessary for one fixed H1: reset to |+>
plus = [sp.Matrix([[1, 0], [1, 0]]) / sp.sqrt(2), sp.Matrix([[0, 1], [0, 1]]) / sp.sqrt(2)]
assert is_tp(plus) and not channel(plus, sp.eye(2)).equals(sp.eye(2))
for e1 in ([0, 1], [0, 5]):
    assert mean_exp(q, thermal(q, [0, 1]), trans(plus), [0, 1], e1) == Z(q, e1) / Z(q, [0, 1])

# classical ring of 5 cells: any permutation of cells
cE0, cE1 = [0, 1, 1, 2, 4], [3, 0, 1, 0, 2]
for P in swaps_and_perms(5):
    assert mean_exp(q, thermal(q, cE0), trans([P]), cE0, cE1) == Z(q, cE1) / Z(q, cE0)

# contact with a bath: switch, then a step that keeps the thermal weight of the present setting
def step(q, E, a):
    pi = thermal(q, E)
    n = len(E)
    return sp.Matrix(n, n, lambda y, x: a * pi[y] + (1 - a) * int(x == y))  # K[y|x]

levels = [[0, 1, 3], [1, 0, 2], [2, 2, 0]]
p0 = thermal(q, levels[0])
total = 0
for x0 in range(3):
    for x1 in range(3):
        for x2 in range(3):
            K1, K2 = step(q, levels[1], R(1, 3)), step(q, levels[2], R(1, 2))
            W = (levels[1][x0] - levels[0][x0]) + (levels[2][x1] - levels[1][x1])
            total += p0[x0] * K1[x1, x0] * K2[x2, x1] * q**W
assert sp.simplify(total - Z(q, levels[2]) / Z(q, levels[0])) == 0

# the bath step must keep the thermal weight: a reset between two switchings breaks the equality
lv = [[0, 1], [0, 2], [0, 3]]
Kr = sp.Matrix([[1, 1], [0, 0]])
val = sum(thermal(q, lv[0])[a] * Kr[b, a] * q**((lv[1][a] - lv[0][a]) + (lv[2][b] - lv[1][b]))
          for a in range(2) for b in range(2))
assert val != Z(q, lv[2]) / Z(q, lv[0])
assert Kr * sp.Matrix(thermal(q, lv[1])) != sp.Matrix(thermal(q, lv[1]))

# strong coupling: two two-level units, H = a*s + b*t + g*s*t
states = [(s, t) for s in (0, 1) for t in (0, 1)]
H = lambda a: [a * s + 1 * t + 2 * s * t for s, t in states]
ZB = Z(q, [0, 1])
Zstar = lambda a: sum(q**(a * s) * sum(q**(t + 2 * s * t) for t in (0, 1)) / ZB for s in (0, 1))
for P in swaps_and_perms(4):
    val = mean_exp(q, thermal(q, H(0)), trans([P]), H(0), H(3))
    assert val == sp.simplify(Zstar(3) / Zstar(0))
    assert val != Z(q, [0, 3]) / Z(q, [0, 0])  # bare system free energy is wrong
print("F01 PASS")

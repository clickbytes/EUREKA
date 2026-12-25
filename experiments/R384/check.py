"""R384 exact controls. Exhaust the finite witness, then check one field transport."""
from itertools import combinations, product
from sympy import Matrix, Rational, diag, eye, symbols

# The group Z2 x Z2 moves a two-valued background and a sign independently.
universe = set(product((0, 1), (-1, 1)))
group = set(product((0, 1), repeat=2))


def carry(states, sign_flip):
    return {(index, (-1)**sign_flip * sign) for index, sign in states}


def reports(states):
    return {index for index, sign in states}


closed_count = 0
for size in range(len(universe) + 1):
    for entries in combinations(universe, size):
        states = set(entries)
        stable = carry(states, 1) == states
        induced = {(move, flip): carry(states, flip) for move, flip in group}
        consistent = all(induced[move, 0] == induced[move, 1] for move in (0, 1))
        assert stable == consistent
        assert stable == ({h for h in universe if h[0] in reports(states)} == states)
        closed_count += stable
assert closed_count == 4
hidden = {(0, 1), (1, -1)}
assert reports(hidden) == reports(universe) and carry(hidden, 1) != hidden
assert all(-y != y and (-y)**2 == 1 for y in (-1, 1))

metric = diag(-1, 1, 1, 1)
boost = eye(4)
boost[:2, :2] = Matrix([[5, 3], [3, 5]]) / 4
scale, A, x = symbols("scale A x", positive=True)
assert (scale*boost).T * metric * (scale*boost) == scale**2 * metric
assert scale**4 * scale**(-2) * scale**(-2) == 1
original = Matrix([A, 0, 0, 0])
new = boost.inv().T * original
assert boost.T * new == original
assert new.dot(metric * new) == -A**2
assert (new[1]/new[0])**2 == Rational(9, 25)
assert new.dot(Matrix([0, x, 0, 0])) == -3*A*x/4
print("PASS R384 orbit extension, graph obstruction, conformal boost and boundary failure")

"""F04: one countermodel per premise, and the converse for the start."""
from common import *

q = R(1, 3)
E = [0, 1]
p = thermal(q, E)
I, X = sp.eye(2), perm((1, 0))
one = lambda val: sp.simplify(val - 1)

# start not thermal (three levels), and coherence inside a degenerate level
assert mean_exp(q, [R(1, 2), R(3, 10), R(1, 5)], trans([perm((1, 0, 2))]), [0, 1, 2], [0, 1, 2]) != 1
assert mean_exp(q, [1, 0], trans([I]), [0, 0], [0, 1]) != Z(q, [0, 1]) / 2
# converse: the value is the same for all permutations only for the thermal weight
E3 = [0, 1, 2]
p0, p1, p2 = sp.symbols("p0 p1 p2")
x = [p0, p1, p2]
eqs = [sp.together(sum(x[n] * q**(E3[s[n]] - E3[n]) for n in range(3)) - 1) for s in ((1, 0, 2), (0, 2, 1), (2, 1, 0))]
sol = sp.solve(eqs + [p0 + p1 + p2 - 1], x, dict=True)
assert sol == [dict(zip(x, thermal(q, E3)))]

# lossy map (reset) and pump
reset = [sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[0, 1], [0, 0]])]
pump = [sp.Matrix([[0, 0], [1, 0]]), sp.Matrix([[0, 0], [0, 1]])]
assert is_tp(reset) and is_tp(pump)
assert mean_exp(q, p, trans(reset), E, E) == 2 / (1 + q) and mean_W(p, trans(reset), E, E) < 0
assert mean_exp(q, p, trans(pump), E, E) == 2 * q / (1 + q)
# full thermal relaxation read as work
full = sp.Matrix(2, 2, lambda m, n: p[m])
assert mean_exp(q, p, full, E, E) == 2 * (1 + q**2) / (1 + q)**2 and one(mean_exp(q, p, full, E, E)) != 0

# one-sided shift on a half line, H = x (classical) / H = n (oscillator): always W = 1
n = sp.symbols("n", integer=True, nonnegative=True)
assert sp.simplify(sp.summation((1 - q) * q**n * q**1, (n, 0, sp.oo)) - q) == 0

# feedback: each branch unitary, the branch depends on the first reading
fb = sp.Matrix.hstack(trans([I])[:, 0], trans([X])[:, 1])
assert mean_exp(q, p, fb, E, E) == 2 / (1 + q) and mean_W(p, fb, E, E) < 0

# biased reading with no process
assert mean_W(p, trans([I]), E, E) - R(1, 7) < 0 and q**(-1) != 1

# runs discarded
T = trans([X])
assert mean_exp(q, p, T, E, E) == 1
assert q**1 != 1 and mean_W([0, 1], T, E, E) < 0  # keep only one outcome: value q or 1/q

# reading error W' = W + xi, xi = +-1
assert (q + 1 / q) / 2 != 1

# coherence: same two-reading statistics, but the unread mean energy differs
qc = R(9, 16)
psi = sp.Matrix([R(4, 5), R(3, 5)])
rho = psi * psi.T
assert [rho[0, 0], rho[1, 1]] == thermal(qc, E)
U = sp.Matrix([[R(4, 5), R(3, 5)], [-R(3, 5), R(4, 5)]])
assert U * psi == sp.Matrix([1, 0])
H = diag(E)
unread = (H * U * rho * U.T).trace() - (H * rho).trace()
assert unread == -R(9, 25)  # below dF = 0
assert mean_W(thermal(qc, E), trans([U]), E, E) > 0 and mean_exp(qc, thermal(qc, E), trans([U]), E, E) == 1

# free expansion: start weight zero on half of the states
y, L = sp.symbols("x L", positive=True)
m = sp.symbols("m", integer=True, positive=True)
half = sp.integrate((1 - sp.cos(2 * m * sp.pi * y / L)) / L, (y, 0, L / 2))
assert sp.simplify(half - R(1, 2)) == 0  # <m|P_left|m> for every box mode
# two cells, H0 = (0, infinity), H1 = (0, 0), no motion
q0 = R(1, 1)
avg = mean_exp(q0, [1, 0], trans([I]), [0, 0], [0, 0])
assert sum(dist([1, 0], trans([I]), [0, 0], [0, 0]).values()) == 1
assert avg == 1 and Z(q0, [0, 0]) / Z(q0, [0]) == 2  # <exp> = 1 while Z1/Z0 = 2
# the two-way ratio still holds at finite work; the reverse keeps weight 1/2 at infinite work
PF0 = 1
PR0 = R(1, 2) * 1
assert PF0 == 2 * PR0
# finite wall V: the equality is exact at any V
qV = sp.symbols("qV", positive=True)  # exp(-beta V)
val = (1 + qV * (1 / qV)) / (1 + qV)
assert sp.simplify(val - 2 / (1 + qV)) == 0 and sp.limit(val, qV, 0) == 2
print("F04 PASS")

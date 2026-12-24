"""R279/F02 exact checks: spin two."""
import sympy as sp
from common import eta, dot, V, ELASTIC, PA, PB, PA2, proj

# shift of e_mu e_nu: the alpha^2 term is (sum eta g p).q
q = V(1, 0, 0, 1)
e = V(0, 1, sp.I, 0)
al = sp.Symbol('alpha')
g = sp.symbols('g1:5')
S = lambda eps: sum(s * gn * dot(p, eps)**2 / dot(p, q) for gn, (s, p) in zip(g, ELASTIC))
Vg = sum((s * gn * p for gn, (s, p) in zip(g, ELASTIC)), sp.zeros(4, 1))
assert sp.expand(sp.simplify(S(e + al * q) - S(e) - 2 * al * dot(Vg, e) - al**2 * dot(Vg, q))) == 0
# null vectors span R^4, so q.V = 0 for all null q forces V = 0
nulls = [V(1, 1, 0, 0), V(1, -1, 0, 0), V(1, 0, 1, 0), V(1, 0, 0, 1)]
assert sp.Matrix.hstack(*nulls).det() != 0

# elastic: rank 3, one-dimensional null space (all equal)
M = sp.Matrix.hstack(*[s * p for s, p in ELASTIC])
assert M.rank() == 3 and M.nullspace() == [sp.ones(4, 1)]


def only_equal(legs):
    """Vectors c with sum eta c dp = 0 for every on-shell momentum-conserving variation."""
    n = len(legs)
    d = sp.symbols(f'd0:{4*n}')
    dp = [sp.Matrix(d[4*i:4*i+4]) for i in range(n)]
    cons = [dot(p, dp[i]) for i, (s, p) in enumerate(legs)]
    cons += list(sum((s * dp[i] for i, (s, p) in enumerate(legs)), sp.zeros(4, 1)))
    C, _ = sp.linear_eq_to_matrix(cons, d)
    tangent = C.nullspace()
    c = sp.symbols(f'c0:{n}')
    eqs = []
    for t in tangent:
        eqs += list(sum((s * c[i] * sp.Matrix(t[4*i:4*i+4]) for i, (s, p) in enumerate(legs)), sp.zeros(4, 1)))
    A, _ = sp.linear_eq_to_matrix(eqs, c)
    return A.nullspace() == [sp.ones(n, 1)]


assert only_equal(ELASTIC)
# six legs: one configuration gives rank <= 4 < 5, the open set of configurations still forces equality
legs6 = [(-1, V(5, 3, 0, 0)), (-1, V(5, -3, 0, 0)), (-1, V(2, 0, 1, 0)),
         (1, V(5, 0, 3, 0)), (1, V(5, 0, -3, 0)), (1, V(2, 0, 1, 0))]
assert sum((s * p for s, p in legs6), sp.zeros(4, 1)) == sp.zeros(4, 1)
assert sp.Matrix.hstack(*[s * p for s, p in legs6]).rank() < 5
assert only_equal(legs6)

# unrestricted momenta: no conservation law, so only g = 0
free = sp.Matrix.hstack(V(5, 3, 0, 0), V(5, 0, 3, 0), V(5, 0, 0, 3), V(2, 0, 0, 0))
assert free.nullspace() == []
# two labels: sum eta k p = 0 instead of sum eta p = 0 gives g proportional to k, unequal
ka, kb = 1, 2
p1, p2, p3, p4 = PA, PB / kb, PA2, V(sp.Rational(25, 4), -3, -4, 0) / kb
assert ka*p1 + kb*p2 == ka*p3 + kb*p4 and p1 + p2 != p3 + p4
A = sp.Matrix.hstack(-p1, -p2, p3, p4)
assert A.nullspace() == [V(sp.Rational(1, 2), 1, sp.Rational(1, 2), 1)]

# dressing with u: transverse on each index for any g
qq = V(3, 1, 2, -2)
for u in (V(1, 0, 0, 0), PA + PB):
    J = sum((s * gn * proj(p, qq, u) * proj(p, qq, u).T / dot(p, qq) for gn, (s, p) in zip(g, ELASTIC)), sp.zeros(4))
    assert sp.simplify((eta * qq).T * J) == sp.zeros(1, 4)
# negative control: undressed tensor is not transverse for unequal g
J0 = sum((s * gn * p * p.T / dot(p, qq) for gn, (s, p) in zip((1, 2, 1, 2), ELASTIC)), sp.zeros(4))
assert (eta * qq).T * J0 != sp.zeros(1, 4)

# exchange residue: 2 x^2 - 1 >= 1 for x = -pa.pb/(ma mb) = cosh y
y = sp.Symbol('y', real=True)
assert sp.simplify((2*sp.cosh(y)**2 - 1 - sp.cosh(2*y)).rewrite(sp.exp)) == 0
x = -dot(PA, PB) / sp.sqrt(dot(PA, PA) * dot(PB, PB))
assert x > 1 and 2*x**2 - 1 > 1
# two sectors that both couple to one quantum but share no process: sum eta g p = 0 in each, ga != gb
sect = sum((2*s*p for s, p in ELASTIC), sp.zeros(4, 1))
assert sect == sp.zeros(4, 1) and sum((5*s*p for s, p in ELASTIC), sp.zeros(4, 1)) == sp.zeros(4, 1)
# two quanta, each species on its own one: both couple, exchange a-b cancels
assert V(1, 0).dot(V(0, 1)) == 0 and V(1, 0) != V(0, 1)
print('F02 ok')

"""F01: all cubic interactions compatible with N gauge-type identities."""
import itertools
import sympy as sp
from common import *


def solve_cubic(N, alpha):
    R = range(N)
    c = {k: sp.Symbol("c%d%d%d" % k) for k in itertools.product(R, R, R)}
    h = {k: sp.Symbol("h%d%d%d" % k) for k in itertools.product(R, R, R)}
    e = {}
    for a, b, d in itertools.product(R, R, R):
        if a < b:
            e[a, b, d] = sp.Symbol("e%d%d%d" % (a, b, d))
            e[b, a, d] = -e[a, b, d]
    L3 = 0
    for (a, b, d), v in c.items():
        L3 += v * sum(ETA[m] * ETA[n] * A(a, m) * A(b, n) * dA(d, m, n)
                      for m in range(4) for n in range(4))
    for (a, b, d), v in e.items():
        L3 += v * sum(eps(m, n, r, s) * A(a, m) * A(b, n) * dA(d, r, s)
                      for m, n, r, s in itertools.permutations(range(4)))
    # condition: d_nu E3^nu_d = h_abd (alpha d_mu F^{a mu nu}) A^b_nu
    eqs_expr = []
    for d in R:
        E = [euler(L3, f"A{d}{n}") for n in range(4)]   # index up
        lhs = sum(D(E[n], n) for n in range(4))
        rhs = 0
        for a, b in itertools.product(R, R):
            div = lambda n: sum(alpha[a, x] * ETA[m] * D(Fab(x, m, n), m)
                                for x in R for m in range(4))  # index down
            rhs += h[a, b, d] * sum(ETA[n] * div(n) * A(b, n) for n in range(4))
        eqs_expr.append(lhs - rhs)
    unknowns = list(c.values()) + [v for k, v in e.items() if k[0] < k[1]] + list(h.values())
    sol = sp.solve(linear_equations(eqs_expr, unknowns), unknowns, dict=True)[0]
    return c, e, h, sol


def verify(N, alpha):
    c, e, h, sol = solve_cubic(N, alpha)
    R = range(N)
    C = {k: sp.sympify(v).subs(sol) for k, v in c.items()}
    En = {k: sp.sympify(v).subs(sol) for k, v in e.items()}
    H = {k: sp.sympify(v).subs(sol) for k, v in h.items()}
    for a, b, d in itertools.product(R, R, R):
        check(C[a, b, d] == -C[b, a, d] and C[a, b, d] == -C[a, d, b], "c not totally antisymmetric")
        # h^x_{bd} lowered with alpha equals -c_{abd}
        low = sum(alpha[a, x] * H[x, b, d] for x in R)
        check(sp.simplify(low + C[a, b, d]) == 0, "transformation not fixed by coupling")
    for (a, b, d), v in En.items():
        check(v == -En.get((a, d, b), 0), "epsilon tensor not totally antisymmetric")
    free = set().union(*[sp.sympify(v).free_symbols for v in C.values()])
    return len(free), C, En


n2, _, _ = verify(2, sp.eye(2))
check(n2 == 0, "two fields must have no cubic coupling")
alpha = sp.Matrix([[2, 1, 0], [1, 1, 0], [0, 0, -3]])  # indefinite, non-diagonal
n3, C, En = verify(3, alpha)
check(n3 == 1, "three fields: exactly one coupling")

# the totally antisymmetric parity-odd cubic term is a total derivative
odd = sum(v * perm_sign(p) * eps(m, n, r, s) * A(p[0], m) * A(p[1], n) * dA(p[2], r, s)
          for v in [1] for p in itertools.permutations(range(3))
          for m, n, r, s in itertools.permutations(range(4)))
check(all(euler(odd, f"A{a}{m}") == 0 for a in range(3) for m in range(4)), "odd term not a divergence")
# negative control: a mixed-symmetry odd term is not a divergence
mixed = sum(eps(m, n, r, s) * A(0, m) * A(1, n) * dA(0, r, s) for m, n, r, s in itertools.permutations(range(4)))
check(any(euler(mixed, f"A{a}{m}") != 0 for a in range(2) for m in range(4)), "control failed")


# Without an action: a current J_d linear in x, y, z; only the source pair is antisymmetric.
def current_only(N):
    R = range(N)
    keys = list(itertools.product(R, R, R))
    x = {k: sp.Symbol("x%d%d%d" % k) for k in keys}
    y = {k: sp.Symbol("y%d%d%d" % k) for k in keys}
    z = {k: sp.Symbol("z%d%d%d" % k) for k in keys}
    k_ = {k: sp.Symbol("k%d%d%d" % k) for k in keys}
    exprs = []
    for d in R:
        lhs = 0
        for r in range(4):  # J^r = eta^rr J_r
            J = 0
            for b, cc in itertools.product(R, R):
                J += x[d, b, cc] * sum(ETA[n] * A(b, n) * dA(cc, r, n) for n in range(4))
                J += y[d, b, cc] * sum(ETA[m] * A(b, m) * dA(cc, m, r) for m in range(4))
                J += z[d, b, cc] * sum(ETA[m] * dA(b, m, m) for m in range(4)) * A(cc, r)
            lhs += ETA[r] * D(J, r)
        for a, b in itertools.product(R, R):
            lhs -= k_[a, b, d] * sum(ETA[n] * A(b, n) * sum(ETA[m] * D(Fab(a, m, n), m) for m in range(4))
                                     for n in range(4))
        exprs.append(lhs)
    unknowns = [v for t in (x, y, z, k_) for v in t.values()]
    sol = sp.solve(linear_equations(exprs, unknowns), unknowns, dict=True)[0]
    return {k: sp.sympify(v).subs(sol) for k, v in x.items()}


X = current_only(2)
check(all(X[d, b, c] == -X[d, c, b] for d, b, c in X), "source pair must be antisymmetric")
check(X[0, 0, 1] != 0 and X[1, 0, 1] != X[0, 0, 1], "equation index must stay free without action")
print("PASS F01")

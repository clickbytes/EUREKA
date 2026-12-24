"""F02: the next degree forces the Jacobi identity."""
import itertools
import sympy as sp
from common import *

R4 = range(4)

# 1. The obstruction is never a total divergence unless the Jacobiator vanishes.
J = antisym_tensor(4, 4, {(0, 1, 2, 3): sp.Symbol("j")})
d = 3
Phi = sum(v * ETA[m] * ETA[n] * Fab(a, m, n) * A(b, m) * A(c, n)
          for (a, b, c, dd), v in J.items() if dd == d for m in R4 for n in R4)
e, b, c = 0, 1, 2
for rho in R4:
    E = euler(Phi, f"A{e}{rho}")
    jet = {s: 0 for s in E.free_symbols if str(s) != "j"}
    jet[A(c, 2)] = 1          # A^c along y
    jet[dA(b, 1, 1)] = 1      # d_x A^b_x
    val = sp.expand(E.subs(jet))
    # only the y component survives, and it is proportional to the Jacobiator
    if rho == 2:
        check(val != 0 and val.free_symbols == {sp.Symbol("j")}, "obstruction vanished")
    else:
        check(val == 0, "unexpected component")


# 2. Direct solution with a completely general quartic term.
def degree_two(N, f):
    R = range(N)
    pairs = [(a, b) for a in R for b in R if a <= b]
    q = {}
    X = 0
    dot = lambda a, b: sum(ETA[m] * A(a, m) * A(b, m) for m in R4)
    for i, p in enumerate(pairs):
        for s in pairs[i:]:
            q[p, s] = sp.Symbol("q%d%d%d%d" % (p + s))
            X += q[p, s] * dot(*p) * dot(*s)
    for idx in itertools.combinations(R, 4):
        q[idx] = sp.Symbol("p%d%d%d%d" % idx)
        X += q[idx] * sum(eps(*m) * A(idx[0], m[0]) * A(idx[1], m[1]) * A(idx[2], m[2]) * A(idx[3], m[3])
                          for m in itertools.permutations(R4))

    def full(a, m, n):
        return Fab(a, m, n) + sum(v * A(bb, m) * A(cc, n) for (aa, bb, cc), v in f.items() if aa == a)

    L = sp.expand(-sum(contract2(lambda m, n: full(a, m, n), lambda m, n: full(a, m, n)) for a in R) / 4 + X)
    E = {(a, r): euler(L, f"A{a}{r}") for a in R for r in R4}
    residual = []
    for dd in R:
        N_d = sum(D(E[dd, r], r) for r in R4)
        N_d -= sum(v * E[a, r] * A(bb, r) for (a, bb, cc), v in f.items() if cc == dd for r in R4)
        residual.append(sp.expand(N_d))
    unknowns = list(q.values())
    return sp.linsolve(linear_equations(residual, unknowns), unknowns), unknowns


su2 = antisym_tensor(3, 3, {(0, 1, 2): 1})
sol, unk = degree_two(3, su2)
check(sol != sp.EmptySet, "su(2) must be consistent")
check(all(v == 0 for v in next(iter(sol))), "quartic correction must vanish")

# totally antisymmetric, but e_123 + e_145 violates the Jacobi identity
bad = antisym_tensor(5, 3, {(0, 1, 2): 1, (0, 3, 4): 1})
jac = [sum(bad.get((a, b, x), 0) * bad.get((x, c, dd), 0) + bad.get((a, c, x), 0) * bad.get((x, dd, b), 0)
           + bad.get((a, dd, x), 0) * bad.get((x, b, c), 0) for x in range(5))
       for a, b, c, dd in itertools.product(range(5), repeat=4)]
check(any(jac), "control tensor must violate Jacobi")
sol, _ = degree_two(5, bad)
check(sol == sp.EmptySet, "a quartic term repaired a non-Lie tensor")
print("PASS F02")

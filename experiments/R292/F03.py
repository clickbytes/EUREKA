from sympy import solve, symbols, limit, oo, simplify, Matrix, zeros, sqrt, KroneckerDelta

lam, lp, k, w, c, n, ng, N = symbols('lambda lambda_p k omega c n n_g N', positive=True)
E = lam*w*N

ratio = lp*k*N/E
sol = [s for s in [lam, 2*lam] if simplify(limit(ratio, N, oo).subs(lp, s) - k/w) == 0]
assert sol == [lam]

# countermodel to KMR: large-N ratio right, first step doubled
Kc = lambda m: lam*k*(m + 1 - (1 if m == 0 else 0))
assert Kc(1) - Kc(0) == 2*lam*k
assert limit(lam*k*(N + 1)/E, N, oo) == k/w
assert Kc(3) - Kc(2) == lam*k                 # not one constant times the generator
# countermodel to KMR: constant times the generator, wrong constant
assert limit(2*lam*k*N/E, N, oo) != k/w

# per-step values with n=3/2, n_g=2 differ
tot, lig, pse = lam*w/c, lam*w/(c*ng), n*lam*w/c
vals = [e.subs({lam: 1, w: 1, c: 1, n: symbols('a') if False else 3, ng: 4}) for e in (tot, lig, pse)]
assert len(set(vals)) == 3
assert simplify(pse.subs(n, c*k/w) - lam*k) == 0

# truncated ladder: K proportional to N commutes with the energy
d = 4
num = Matrix.diag(*range(d))
H, K = lam*w*num, lam*k*num
assert H*K - K*H == zeros(d, d)
# KMR: ratio in every state of a truncated mode fixes K = lambda k N (polarisation)
ms = symbols('m0:16')
Kg = Matrix(d, d, lambda i, j: ms[d*min(i, j) + max(i, j)])
Z = Kg - (k/w)*H
eqs = [Z[i, j] for i in range(d) for j in range(i, d)]
fix = solve(eqs, list(Kg.free_symbols & set(ms)), dict=True)[0]
assert (Kg.subs(fix) - lam*k*num).applyfunc(simplify) == zeros(d, d)
print('F03 ok')

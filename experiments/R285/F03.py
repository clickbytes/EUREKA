"""F03: the average statement."""
from common import *

q = R(1, 2)
kT = 1 / sp.log(1 / q)
E0, E1 = [0, 1, 2], [0, 3, 4]
p = thermal(q, E0)
dF = -kT * sp.log(Z(q, E1) / Z(q, E0))
for U in swaps_and_perms(3) + [rot(3, 0, 2), rot(3, 0, 1) * rot(3, 1, 2)]:
    T = trans([U])
    assert sp.N(mean_W(p, T, E0, E1) - dF, 40) >= 0
    # <W> - dF = kT [S(rho_t) - S(rho_0) + D(rho_t || rho_1)]
    rt = U * diag(p) * U.H
    lhs = mean_W(p, T, E0, E1) - dF
    cross = -sum(rt[m, m] * sp.log(thermal(q, E1)[m]) for m in range(3))  # = S(rt) + D(rt||r1)
    S0 = -sum(x * sp.log(x) for x in p)
    assert abs(sp.N(lhs - kT * (cross - S0), 50)) < sp.Float("1e-40")

# single runs can give work
assert min(dist(thermal(q, [0, 1]), trans([perm((1, 0))]), [0, 1], [0, 1])) < 0

# cyclic, one copy: a passive, non-thermal state does no work but breaks the equality
pp = [R(1, 2), R(3, 10), R(1, 5)]
E = [0, 1, 2]
assert all(mean_W(pp, trans([U]), E, E) >= 0 for U in swaps_and_perms(3))
x = sp.symbols("x", positive=True)  # x = exp(beta)
roots = []
for s in ((1, 0, 2), (0, 2, 1)):
    eq = sum(pp[n] * x**(n - s[n]) for n in range(3)) - 1
    roots.append(set(sp.solve(sp.numer(sp.together(eq)), x)) - {1})
assert roots == [{R(5, 3)}, {R(3, 2)}]

# the bound for every sudden change of H forces the thermal start: H1 = -kT ln(rho)
r0 = thermal(q, E)
W = sum(pp[n] * (-kT * sp.log(pp[n]) - E[n]) for n in range(3))
dFs = -kT * sp.log(sum(pp) / Z(q, E))
D = sum(pp[n] * sp.log(pp[n] / r0[n]) for n in range(3))
assert abs(sp.N(W - dFs + kT * D, 50)) < sp.Float("1e-40") and sp.N(W - dFs) < 0

# negative temperature reverses the bound
qn = R(3, 1)  # exp(-beta) > 1
assert mean_W(thermal(qn, [0, 1]), trans([perm((1, 0))]), [0, 1], [0, 1]) < 0
assert mean_exp(qn, thermal(qn, [0, 1]), trans([perm((1, 0))]), [0, 1], [0, 1]) == 1
print("F03 PASS")

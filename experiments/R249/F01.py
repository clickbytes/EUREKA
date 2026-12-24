"""R249 F01 exact checks: divergence identities and Noether identity."""
from itertools import product
import sympy as sp

x = sp.symbols("t x y z")
eta = sp.diag(-1, 1, 1, 1)
al, be, ga, kap, g, m2, lam = sp.symbols("alpha beta gamma kappa g m2 lambda")
A_low = [sp.Function(f"A{i}")(*x) for i in range(4)]
A = [eta[i, i] * A_low[i] for i in range(4)]
F_up = [[eta[m, m] * eta[n, n] * (sp.diff(A_low[n], x[m]) - sp.diff(A_low[m], x[n]))
         for n in range(4)] for m in range(4)]
d_up = lambda f, n: eta[n, n] * sp.diff(f, x[n])
dF = [sum(sp.diff(F_up[m][n], x[m]) for m in range(4)) for n in range(4)]
div = lambda V: sum(sp.diff(V[n], x[n]) for n in range(4))
box = lambda f: sum(eta[m, m] * sp.diff(f, x[m], 2) for m in range(4))

# Theorem A: the massless left side has no divergence.
assert sp.simplify(div(dF)) == 0
# The beta model: divergence of the left side is beta box(div A), not zero.
lhs = [al * dF[n] + be * d_up(div(A), n) for n in range(4)]
assert sp.simplify(div(lhs) - be * box(div(A))) == 0
assert sp.simplify(div(lhs)) != 0
# beta = alpha gives a plain wave operator.
assert all(sp.simplify(lhs[n].subs(be, al) - al * box(A[n])) == 0 for n in range(4))
# Proca: left side minus gamma A has divergence -gamma div A.
assert sp.simplify(div([al * dF[n] - ga * A[n] for n in range(4)]) + ga * div(A)) == 0

# Theorem B and its failure: complex scalar, P and Q = conjugate of P.
P, Q = sp.Function("P")(*x), sp.Function("Q")(*x)
DP = [sp.diff(P, x[m]) - sp.I * g * A_low[m] * P for m in range(4)]
DQ = [sp.diff(Q, x[m]) + sp.I * g * A_low[m] * Q for m in range(4)]
L = (-sum(eta[m, m] * DQ[m] * DP[m] for m in range(4)) - m2 * P * Q - lam * (P * Q) ** 2
     - kap * (P ** 2 + Q ** 2) / 2)

def euler(field):
    return sum(sp.diff(L.diff(sp.diff(field, x[m])), x[m]) for m in range(4)) - L.diff(field)

j = [sp.I * P * L.diff(sp.diff(P, x[m])) - sp.I * Q * L.diff(sp.diff(Q, x[m])) for m in range(4)]
delta_L = -sp.I * kap * (P ** 2 - Q ** 2)          # variation of L under P -> e^{i theta} P
identity = div(j) - (sp.I * P * euler(P) - sp.I * Q * euler(Q)) - delta_L
assert sp.expand(identity) == 0
# On shell (euler = 0) div j = delta_L: zero only for kappa = 0 (negative control).
assert delta_L.subs(kap, 0) == 0 and delta_L != 0
# The source of A is -g j.
for m in range(4):
    assert sp.expand(L.diff(A_low[m]) + g * j[m]) == 0

# Proca Legendre step: stationary value in A0 is C^2/(2 gamma) >= 0.
A0, C = sp.symbols("A0 C")
h = -ga * A0 ** 2 / 2 + A0 * C
s = sp.solve(h.diff(A0), A0)[0]
assert sp.simplify(h.subs(A0, s) - C ** 2 / (2 * ga)) == 0

# Without minimal coupling the source of light is not the phase current (review witness).
M, c = sp.symbols("M c", positive=True)
rho = sp.Function("rho")(*x)                                   # |Phi|^2
Jm = [-2 * c * rho * A[n] for n in range(4)]
dA = sp.Symbol("dA")
con = -M**2 * dA - 2 * c * (rho * dA + sum(A[n] * sp.diff(rho, x[n]) for n in range(4)))
divJ = sp.simplify(M**2 * sp.solve(con, dA)[0])
assert divJ != 0 and divJ.subs(c, 0) == 0

# K = 0 witness: rho = 0 and div J = -lap(div a) is not zero.
X = sp.symbols("X Y Z")
ax = [sp.Function(f"a{i}")(*X) for i in range(3)]
dv = sum(sp.diff(ax[i], X[i]) for i in range(3))
lap = lambda f: sum(sp.diff(f, v, 2) for v in X)
curlcurl = [sp.diff(dv, X[i]) - lap(ax[i]) for i in range(3)]
Jk = [curlcurl[i] - sp.diff(dv, X[i]) for i in range(3)]
assert sp.simplify(sum(sp.diff(Jk[i], X[i]) for i in range(3)) + lap(dv)) == 0

# Gradient source with beta (div A)^2 only.
s = sp.Function("s")(*x)
assert all(sp.simplify(be * d_up(-s / be, n) + d_up(s, n)) == 0 for n in range(4))

# Complex mass: phase-symmetric equation without a real action does not conserve charge.
e = sp.symbols("epsilon", positive=True)
boxP, boxQ = (m2 + sp.I * e) * P, (m2 - sp.I * e) * Q
dj = sp.I * (P * boxQ - Q * boxP)                  # div of i(P dQ - Q dP)
assert sp.simplify(dj - 2 * e * P * Q) == 0
print("F01 ok")

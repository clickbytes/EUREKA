"""R249 independent review: exact checks of the reviewer's own witnesses."""
import sympy as sp

R = sp.Rational
x = sp.symbols("t x y z")
eta = sp.diag(-1, 1, 1, 1)
M, c = sp.symbols("M c", positive=True)

# 1. Phase symmetry + real action does not conserve the SOURCE OF LIGHT without minimal coupling.
# L = -F^2/4 - (M^2 + 2c|P|^2) A^2/2 - |dP|^2 - V(|P|), A untouched by the phase.
A = [sp.Function(f"A{i}")(*x) for i in range(4)]            # lower index
rho = sp.Function("rho")(*x)                                 # |P|^2
up = [eta[i, i] * A[i] for i in range(4)]
div = lambda V: sum(sp.diff(V[i], x[i]) for i in range(4))
J = [-2 * c * rho * up[i] for i in range(4)]                  # matter source dS_matter/dA
# light equation d_m F^{mn} - M^2 A^n + J^n = 0; its divergence: -M^2 div A + div J = 0
dA = sp.Symbol("dA")
constraint = -M**2 * dA + (-2 * c * (rho * dA + sum(up[i] * sp.diff(rho, x[i]) for i in range(4))))
sol = sp.solve(constraint, dA)[0]
divJ = sp.simplify(M**2 * sol)
assert divJ != 0 and divJ.subs(c, 0) == 0                     # control: no coupling, conserved
assert sp.simplify(divJ.subs(M, 0)) == 0                      # control: massless light, forced

# 2. F^2 premise removed: alpha = gamma = 0, source a gradient, not conserved.
s = sp.Function("s")(*x)
beta = sp.Symbol("beta")
divA = -s / beta
Jg = [eta[n, n] * sp.diff(s, x[n]) for n in range(4)]
assert all(sp.simplify(beta * eta[n, n] * sp.diff(divA, x[n]) + Jg[n]) == 0 for n in range(4))
assert sp.simplify(div(Jg)) != 0

# 3. Hypercharge conditions, solved independently (nu has charge n).
q, u, d, l, e, n, h = sp.symbols("q u d l e n h")
def anom(p):
    Q, U, D, L, E, N = [sp.sympify(p[k]) for k in (q, u, d, l, e, n)]
    return [sp.expand(a) for a in (2*Q+U+D, 3*Q+L, 6*Q**3+3*U**3+3*D**3+2*L**3+E**3+N**3,
                                   6*Q+3*U+3*D+2*L+E+N)]
ok = lambda p: all(sp.simplify(a) == 0 for a in anom(p))
pt = lambda Q, U, D, L, E, N=0: {q: Q, u: U, d: D, l: L, e: E, n: N}

# One mass term does NOT fix the electric charges (F04 outcome line, F05 table).
p_sm = pt(1, -4, 2, -3, 6)          # h = 3
p_sw = pt(1, 2, -4, -3, 6)          # h = -3 from the up-type term
p_0 = pt(0, 1, -1, 0, 0)            # h = -1 from the up-type term
charge_uL = []
for p, H in ((p_sm, 3), (p_sw, -3), (p_0, -1)):
    assert ok(p) and p[q] + p[u] + H == 0
    charge_uL.append(R(1, 2) + R(p[q], 2 * H))
assert charge_uL == [R(2, 3), R(1, 3), R(1, 2)]
# up + down mass terms still admit a non-SM solution.
assert p_sw[q] + p_sw[d] - (-3) == 0 and p_0[q] + p_0[d] - (-1) == 0
# electron + one quark mass term: unique.
for quark in (u, d):
    for sol_u in (-4*q, 2*q):
        pp = pt(q, sol_u, -2*q - sol_u, -3*q, 6*q)
        eqs = [pp[l] + pp[e] - h, pp[q] + pp[u] + h if quark is u else pp[q] + pp[d] - h]
        res = sp.solve([eq.subs(q, 1) for eq in eqs], h, dict=True)
        assert bool(res) == (sol_u == -4*q)
# With nu^c and no mass term even hypercharge ratios can be irrational.
Q, U = 1, sp.sqrt(2)
p = pt(Q, U, -2*Q-U, -3*Q, 4*Q+U, 2*Q-U)
assert ok(p)

# 4. L_e - L_mu: all mixed anomalies, not only the two the author's script tests.
eps = sp.symbols("eps")
tot = lambda k: sum(2*(R(-1, 2)+eps*s_)**k + (1-eps*s_)**k for s_ in (1, -1))
base = lambda k: 2*(2*R(-1, 2)**k + 1)
assert sp.expand(tot(1) - base(1)) == 0 and sp.expand(tot(3) - base(3)) == 0
assert sp.expand(sum(2*eps*s_ for s_ in (1, -1))) == 0      # [SU2]^2

# 5. A neutral pure pole (q2 = 0, g2 = g) does quantize dyon electric charges.
q1, g1, q2, g2, g = sp.symbols("q1 g1 q2 g2 g")
assert (q1*g2 - q2*g1).subs({q2: 0, g2: g}) == q1*g

# 6. Bressi rescaling: q is charge per nucleon of SF6.
Z, N = 16 + 6*9, 16 + 6*10
assert (Z, Z + N, N) == (70, 146, 76)
f = R(Z + N, N)
assert abs(float(-f/10) + 0.19) < 0.01 and abs(float(f*R(11, 10)) - 2.11) < 0.01
# ---- Second round ----
# 7. All eight mass-term subsets on the three branches (A, B, C).
a = sp.symbols("a", nonzero=True)
branches = {"A": (q, -4*q, 2*q, -3*q, 6*q), "B": (q, 2*q, -4*q, -3*q, 6*q), "C": (0, a, -a, 0, 0)}
higgs = {"U": lambda b: -b[0]-b[1], "D": lambda b: b[0]+b[2], "E": lambda b: b[3]+b[4]}
def charges(b, H):            # multiset of Q = T3 + Y/2H over all left-handed states
    half = R(1, 2)
    y = [sp.cancel(k/(2*H)) for k in b]
    return sorted([half+y[0], -half+y[0], y[1], y[2], half+y[3], -half+y[3], y[4]], key=sp.default_sort_key)
observed = charges(branches["A"], 3*q)
# The observed list is its own negative, so the photon sign cannot make a new list.
assert observed == sorted([-v for v in observed], key=sp.default_sort_key)
half_set = charges(branches["C"], -a)
for terms in ("U", "D", "E", "UD", "UE", "DE", "UDE"):
    found = []
    for name, b in branches.items():
        hs = {sp.simplify(higgs[t](b)) for t in terms}
        if len(hs) == 1 and (H := hs.pop()) != 0:
            got = charges(b, H)
            found.append("obs" if got == observed else "half" if got == half_set else "other")
    assert "other" not in found
    assert ("half" in found) == ("E" not in terms)
assert observed != half_set

# 8. K = 0 witness: exact solution and Galilean invariance of the source term.
X, Y, Z = sp.symbols("X Y Z")
av = sp.Matrix([4*X**3, 0, 0])                                # a = grad X^4, static
dv = sum(av[i].diff(v) for i, v in enumerate((X, Y, Z)))
Jk = -sp.Matrix([dv.diff(X), dv.diff(Y), dv.diff(Z)])         # curl a = 0
assert Jk[0].diff(X) != 0                                     # rho = 0, so continuity fails
ph, r, v1, a1, J1 = sp.symbols("phi rho v a J")
assert sp.expand(-(ph - v1*a1)*r + a1*(J1 - v1*r) - (-ph*r + a1*J1)) == 0

# 9. "Light is the only field": exact solution with constant phi = v and null A = f k.
T = sp.symbols("T")
f = sp.Function("f")(T, X, Y, Z)
k_up, co = [1, 1, 0, 0], (T, X, Y, Z)
assert sum(eta[i, i]*k_up[i]**2 for i in range(4)) == 0       # A^2 = 0, so phi = v solves its equation
assert sum(sp.diff(f*k_up[i], co[i]) for i in range(4)) != 0  # d.J_ext = g^2 v^2 d.A

# 10. Conservation with neither route: massive light, identically conserved source d_m M^{mn}.
Mt = sp.zeros(4)
for i in range(4):
    for j in range(i+1, 4):
        Mt[i, j] = sp.Function(f"M{i}{j}")(*x)
        Mt[j, i] = -Mt[i, j]
src = [sum(sp.diff(Mt[m, n_], x[m]) for m in range(4)) for n_ in range(4)]
assert sp.simplify(div(src)) == 0 and any(v != 0 for v in src)
print("PASS R249 review")

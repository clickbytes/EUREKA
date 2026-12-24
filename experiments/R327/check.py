"""R327 F01/F02: exact trace examples. c = 1, signature -+++, T = -rho + sum of principal stresses."""
import sympy as sp

t, m, v, R, p, Mw, rv, U, x, y, T = sp.symbols("t m v R p M_w rho_v U x y T", positive=True)

# 1. Point particle, any speed: integral of -T over space per unit t is m*sqrt(1-v^2) = m dtau/dt.
vel = sp.Function("v")(t)
gam = 1 / sp.sqrt(1 - vel**2)
T00, Tii = gam * m, gam * m * vel**2
assert sp.simplify((T00 - Tii) - m * sp.sqrt(1 - vel**2)) == 0

# 2. Light in a spherical box: gas (rho = 3p) plus a thin shell with tension S = pR/2.
V, A = sp.Rational(4, 3) * sp.pi * R**3, 4 * sp.pi * R**2
E = 3 * p * V
S = p * R / 2
light_minus_T = E - 3 * p * V
wall_stress = A * (-2 * S)
wall_minus_T = Mw - wall_stress
assert light_minus_T == 0
assert sp.simplify(3 * p * V + wall_stress) == 0          # von Laue: stresses integrate to zero
assert sp.simplify(light_minus_T + wall_minus_T - (Mw + E)) == 0
# Negative control: dropping the wall stresses gives the wrong total.
assert sp.simplify(light_minus_T + Mw - (Mw + E)) != 0

# 3. Plasma with p = T^4 F(g(T)): no rest mass, trace rho - 3p = T^4 beta F'.
g = sp.Function("g")(T)
F = sp.Function("F")
P = T**4 * F(g)
rho = T * sp.diff(P, T) - P
beta = T * sp.diff(g, T)
u_ = sp.Symbol("u")
dF = sp.diff(F(u_), u_).subs(u_, g)
assert sp.simplify((rho - 3 * P - T**4 * beta * dF).doit()) == 0

# 4. Vacuum term T_mn = -rho_v g_mn: trace -4 rho_v, no particle and no rest frame.
eta = sp.diag(-1, 1, 1, 1)
assert (eta.inv() * (-rv * eta)).trace() == -4 * rv

# 5. Plane gravitational wave g and g/U^2 are both vacuum (conformal factor not fixed).
V_, X, Y, u = sp.symbols("V X Y u")
h = sp.Function("f")(u)
def ricci(G, c):
    Gi = sp.simplify(G.inv())
    n = 4
    Ch = [[[sum(Gi[a, d] * (sp.diff(G[d, b], c[e]) + sp.diff(G[d, e], c[b]) - sp.diff(G[b, e], c[d]))
                for d in range(n)) / 2 for e in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, e: sp.simplify(sum(
        sp.diff(Ch[a][b][e], c[a]) - sp.diff(Ch[a][b][a], c[e])
        + sum(Ch[a][a][d] * Ch[d][b][e] - Ch[a][e][d] * Ch[d][b][a] for d in range(n))
        for a in range(n))))
coords = [u, V_, X, Y]
pp = sp.Matrix([[h * (X**2 - Y**2), -1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
zero = sp.zeros(4, 4)
assert ricci(pp, coords) == zero
assert ricci(pp / u**2, coords) == zero
# Negative control: a factor with spacelike gradient does not keep it vacuum.
assert ricci(pp / X**2, coords) != zero

# 6. Spreading light (ray model: six light rays, traceless): N = sqrt(I/I_min - 1) is linear in t.
tau, b, En = sp.symbols("tau b E", positive=True)
I = 0
for i in range(3):
    for s in (1, -1):
        n_ = sp.Matrix([s if k == i else 0 for k in range(3)])
        off = sp.Matrix([b if k == (i + 1) % 3 else 0 for k in range(3)])   # offset at t = 0
        pos = off + n_ * tau
        I += En / 6 * pos.dot(pos)
I = sp.expand(I)
Imin = I.subs(tau, 0)
assert sp.diff(I, tau, 2) == 2 * En
assert sp.simplify(sp.sqrt(I / Imin - 1) - tau / b) == 0      # L = b = sqrt(I_min/E)
assert sp.simplify(Imin / En - b**2) == 0

# 7. Schwarzschild: Riemann components, no annihilated vector, and |C^2|^(1/2) g under Omega(r)^2.
tt, r, th, ph, M = sp.symbols("t r theta phi M", positive=True)
xs = [tt, r, th, ph]
Om = sp.Function("Omega", positive=True)(r)
def weyl_sq_and_riemann(G):
    Gi = G.inv()
    Ch = [[[sp.together(Gi[a, a] * (sp.diff(G[a, b], xs[c]) + sp.diff(G[a, c], xs[b]) - sp.diff(G[b, c], xs[a])) / 2)
            for c in range(4)] for b in range(4)] for a in range(4)]
    Rm = {(a, b, c, d): sp.simplify(G[a, a] * (sp.diff(Ch[a][b][d], xs[c]) - sp.diff(Ch[a][b][c], xs[d])
          + sum(Ch[a][c][e] * Ch[e][b][d] - Ch[a][d][e] * Ch[e][b][c] for e in range(4))))
          for a in range(4) for b in range(4) for c in range(4) for d in range(4)}
    Ric = sp.Matrix(4, 4, lambda b, d: sum(Gi[a, a] * Rm[a, b, a, d] for a in range(4)))
    Rs = sum(Gi[a, a] * Ric[a, a] for a in range(4))
    def W(a, b, c, d):
        g_ = G
        return (Rm[a, b, c, d]
                - (g_[a, c] * Ric[d, b] - g_[a, d] * Ric[c, b] - g_[b, c] * Ric[d, a] + g_[b, d] * Ric[c, a]) / 2
                + Rs * (g_[a, c] * g_[d, b] - g_[a, d] * g_[c, b]) / 6)
    C2 = sum(W(*k)**2 * Gi[k[0], k[0]] * Gi[k[1], k[1]] * Gi[k[2], k[2]] * Gi[k[3], k[3]] for k in Rm)
    return sp.factor(sp.simplify(C2)), Rm
f = 1 - 2 * M / r
gS = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2)
C2, Rm = weyl_sq_and_riemann(gS)
assert sp.simplify(C2 - 48 * M**2 / r**6) == 0
for (a, b_, c, d), val in Rm.items():
    if a != b_ and {a, b_} == {c, d}:
        assert val != 0
    else:
        assert val == 0
Vv = sp.symbols("v0:4")
eqs = [sum(Rm[a, b_, c, d] * Vv[d] for d in range(4)) for a in range(4) for b_ in range(4) for c in range(4)]
assert sp.solve([e for e in eqs if e != 0], Vv, dict=True) == [{x_: 0 for x_ in Vv}]
C2om, _ = weyl_sq_and_riemann(gS * Om**2)
assert sp.simplify(C2om * Om**4 - C2) == 0                     # so sqrt(C^2) g is unchanged
assert sp.simplify(C2om - C2) != 0                             # negative control: C^2 itself is not

print("PASS R327")

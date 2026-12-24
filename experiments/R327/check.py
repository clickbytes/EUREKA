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
# Negative control: a timelike-type factor does not keep it vacuum.
assert ricci(pp / X**2, coords) != zero

print("PASS R327")

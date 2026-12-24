"""R228/F03: exits. R + alpha R^2, Brans-Dicke, trace-free and Rastall forms."""
import sympy as sp

from curv import static_weak

(X, Y, Z), Phi, Psi, Ric, R, G, lap = static_weak()
x = (X, Y, Z)
r = sp.sqrt(X**2 + Y**2 + Z**2)
M, m = sp.symbols("M m", positive=True)
alpha = 1 / (6 * m**2)


def on(expr, phi, psi):
    return expr.subs({Phi: phi, Psi: psi}).doit()


def vanishes(expr):
    # exterior solution: rotation covariance and dependence on m r only, so one point with symbolic m suffices
    pt = {X: sp.Rational(2), Y: sp.Rational(3), Z: sp.Rational(6)}   # r = 7
    return sp.simplify(expr.subs(pt)) == 0


# 1. R + alpha R^2, G = c = 1, linear order outside the source: G_mn + 2 alpha (eta box - dd) R = 0
phi = -(M / r) * (1 + sp.exp(-m * r) / 3)
psi = -(M / r) * (1 - sp.exp(-m * r) / 3)
Rs = on(R, phi, psi)
assert vanishes(Rs - 2 * M * m**2 * sp.exp(-m * r) / r)          # Yukawa scalar
eq00 = on(G[0, 0], phi, psi) + 2 * alpha * (-1) * lap(Rs)        # eta_00 = -1
assert vanishes(eq00)
for i in range(3):
    for j in range(i, 3):
        eq = on(G[i + 1, j + 1], phi, psi) + 2 * alpha * ((lap(Rs) if i == j else 0) - sp.diff(Rs, x[i], x[j]))
        assert vanishes(eq), (i, j)
# control: the Newtonian pair does not solve the fourth-order equations with a Yukawa correction dropped from Psi
assert not vanishes(on(G[0, 0], phi, -M / r) - 2 * alpha * lap(on(R, phi, -M / r)))
rr, mm = sp.symbols("rr mm", positive=True)
gam = (3 - sp.exp(-mm * rr)) / (3 + sp.exp(-mm * rr))
assert sp.limit(gam, mm, sp.oo) == 1 and sp.limit(gam, mm, 0) == sp.Rational(1, 2)

# 2. Brans-Dicke, static weak field. sigma = delta phi / phi0, lap sigma = -8 pi rho / ((3+2w) phi0)
w, rho, p0 = sp.symbols("omega rho phi0", positive=True)
lap_sigma = -8 * sp.pi * rho / ((3 + 2 * w) * p0)
# 00: 2 lap Psi = 8 pi rho/phi0 + lap sigma.  ij: Psi - Phi = sigma
lap_psi = (8 * sp.pi * rho / p0 + lap_sigma) / 2
lap_phi = lap_psi - lap_sigma
assert sp.simplify(lap_psi / lap_phi - (1 + w) / (2 + w)) == 0
assert sp.limit(lap_psi / lap_phi, w, sp.oo) == 1
# the operator identities used above, from the metric
assert sp.expand(G[0, 0] - 2 * lap(Psi)) == 0
for i in range(3):
    for j in range(3):
        D = Phi - Psi
        assert sp.expand(G[i + 1, j + 1] - ((lap(D) if i == j else 0) - sp.diff(D, x[i], x[j]))) == 0

# 2b. Unstabilized fifth direction. 5D linear static dust: h_AB is proportional to T_AB - eta_AB T/3
T00, Tr = 1, -1
h00 = T00 - sp.Rational(-1, 3) * Tr
hij = -sp.Rational(1, 3) * Tr
assert sp.Rational(hij, 1) / h00 == sp.Rational(1, 2)       # the same as Brans-Dicke with omega = 0
assert ((1 + w) / (2 + w)).subs(w, 0) == sp.Rational(1, 2)

# 3. Trace-free form in flat FRW with energy exchange J = -(rho' + 3H(rho+p)), c = 1
t, k, L0 = sp.symbols("t kappa Lambda0")
a = sp.Function("a")(t)
r_, p_ = sp.Function("rho")(t), sp.Function("p")(t)
H = a.diff(t) / a
# FRW components: R_00 = -3 a''/a, R = 6(a''/a + H^2); T_00 = rho, trace = 3p - rho
R00 = -3 * a.diff(t, 2) / a
S = 6 * (a.diff(t, 2) / a + H**2)
tracefree = (R00 + S / 4) - k * (r_ + (3 * p_ - r_) / 4)
Hdot = sp.solve(tracefree, a.diff(t, 2))[0] / a - H**2
assert sp.simplify(Hdot + k * (r_ + p_) / 2) == 0
Lam = 3 * H**2 - k * r_                                 # defines Lambda(t)
J = -(r_.diff(t) + 3 * H * (r_ + p_))
dLam = Lam.diff(t).subs(a.diff(t, 2), a * (Hdot + H**2))
assert sp.simplify(dLam - k * J) == 0                   # Lambda' = kappa J; constant iff J = 0

# 4. Rastall form R_mn + l R g = k T: the divergence of T, and the rewriting as Einstein
l, Rsc, T = sp.symbols("l R T")
# trace: (1+4l) R = k T ; G = k (T_mn + c T g)
c = sp.symbols("c")
csol = sp.solve(sp.Eq(-sp.Rational(1, 2) - l, c * (1 + 4 * l)), c)[0]
assert sp.simplify(csol + (1 + 2 * l) / (2 * (1 + 4 * l))) == 0
assert csol.subs(l, -sp.Rational(1, 2)) == 0

# 5. A nonlocal constant: E = G + F[g] g with F independent of x keeps div E = 0 (nothing to check locally)
print("PASS F03")

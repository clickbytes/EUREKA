"""Independent review checks for R226. Written without reusing the author's code.
Units K=1, signature (-,+,+,+)."""
import sympy as sp


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def zero(e):
    return sp.simplify(e) == 0


# 1. Dimension-four terms with beta=0: energy on the constraint surface at phi=0.
# V = static potential energy density. a = e*(cos kx,0,0), pi=0, phi=0.
al, ka, la, e, k, x = sp.symbols("alpha kappa lambda e k x", real=True)
ax = e * sp.cos(k * x)
dens = -ka * ax**2 * sp.diff(ax, x) + la * ax**4 / 4
mean = sp.integrate(dens * k / (2 * sp.pi), (x, 0, 2 * sp.pi / sp.Symbol("k", positive=True)))
mean = sp.integrate((-ka * ax**2 * sp.diff(ax, x) + la * ax**4 / 4).subs(k, 1), (x, 0, 2 * sp.pi)) / (2 * sp.pi)
check(zero(mean - 3 * la * e**4 / 32), "one-dimensional kappa term averages to zero")
# Negative control: kappa alone needs a non-planar field.
r = sp.symbols("r", positive=True)
f = sp.exp(-r**2)
fp = sp.diff(f, r)
I3 = sp.integrate(sp.expand(4 * sp.pi * r**2 * fp**2 * (sp.diff(f, r, 2) + 2 * fp / r)), (r, 0, sp.oo))
check(I3.is_negative, "radial kappa integral is nonzero")

# 2. beta=0, lambda<0 has a second witness: phi oscillating, div pi from the constraint.
# H density without pi: -(3/4)|lambda| phi^4; pi^2 is O(phi^6/k^2).
M, K = sp.symbols("M K", positive=True)
ph = M * sp.sin(K * x)
pix = sp.integrate(ph**3, x)  # |div pi| = |lambda| phi^3, |lambda|=1
avg = lambda g: sp.simplify(sp.integrate(sp.expand(g.subs(K, 1)), (x, 0, 2 * sp.pi)) / (2 * sp.pi))
check(avg(ph**4) == sp.Rational(3, 8) * M**4, "quartic average")
pix0 = M**3 * (sp.cos(K * x)**3 / 3 - sp.cos(K * x)) / K
check(zero(sp.diff(pix0, x) - ph**3), "constraint solved")
check(sp.degree(sp.expand(avg(pix0.subs(K, 1)**2)), M) == 6, "pi^2 is sixth order, times 1/K^2")

# 3. A smooth homogeneity countermodel: L = -F^2/4 + c (x.x)^2 (E.B)^2.
Ev = sp.Matrix(sp.symbols("E1:4"))
Bv = sp.Matrix(sp.symbols("B1:4"))
c, h, s = sp.symbols("c h s", positive=True)  # h=(x.x)^2
L = (Ev.dot(Ev) - Bv.dot(Bv)) / 2 + c * h * Ev.dot(Bv)**2
H = sum(Ev[i] * sp.diff(L, Ev[i]) for i in range(3)) - L
check(zero(sp.expand(H - (Ev.dot(Ev) + Bv.dot(Bv)) / 2 - c * h * Ev.dot(Bv)**2)), "energy nonnegative")
scaled = L.subs({**{v: v / s**2 for v in [*Ev, *Bv]}, h: h * s**4}, simultaneous=True)
quart = c * h * Ev.dot(Bv)**2
check(zero(scaled.coeff(c) - quart.coeff(c) / s**4), "quartic term has dilation weight four")

# 4. Vector plus scalar: flux of the force on resting test charges around a moving source.
t, y, z, v, kap, Q = sp.symbols("t y z v kappa Q", real=True)
X = sp.symbols("X", real=True)
phi = kap * Q * sp.sqrt(1 - v**2) / (4 * sp.pi * sp.sqrt((X - v * t)**2 + (1 - v**2) * (y**2 + z**2)))
wave = sp.diff(phi, X, 2) + sp.diff(phi, y, 2) + sp.diff(phi, z, 2) - sp.diff(phi, t, 2)
check(zero(wave), "moving scalar solves the free equation off the source")
u = sp.symbols("u", real=True)
a = sp.sqrt(1 - v**2)
ap, vp = sp.symbols("a_p v_p", positive=True)
check(zero(sp.diff(sp.asinh(vp * u / ap) / vp, u) - 1 / sp.sqrt(ap**2 + vp**2 * u**2)), "primitive")
# flux of grad phi = -(kappa Q a / 4 pi) * 2 pi * int_{-1}^{1} du / sqrt(a^2+v^2 u^2)
flux = -kap * Q * a / 2 * 2 * sp.asinh(v / a) / v
Qeff = Q + kap * flux  # vector flux Q plus kappa times scalar flux
val = lambda w: sp.N(Qeff.subs({Q: 1, kap: sp.Rational(1, 2), v: w}), 30)
check(abs(val(sp.Rational(1, 10**6)) - sp.Rational(3, 4)) < sp.Float("1e-12"), "static limit 1-kappa^2")
check(abs(val(sp.Rational(3, 5)) - val(sp.Rational(1, 10**6))) > sp.Float("1e-3"), "flux depends on speed")
check(zero(sp.limit((Qeff / Q - (1 - kap**2)) / v**2, v, 0) - kap**2 / 6), "leading term kappa^2 v^2/6")

# 5. Polarisable probe: its force is quadratic in the sources, so forces do not add.
chi, E1, E2 = sp.symbols("chi E1 E2")
U = lambda E: chi / 2 * (v**2 * E**2 / (1 - v**2))
check(zero(U(E1 + E2) - U(E1) - U(E2) - chi * v**2 * E1 * E2 / (1 - v**2)), "cross term")
check(U(E1 + E2) - U(E1) - U(E2) != 0, "not additive")

# 6. ModMax on a magnetic background: quadratic Lagrangian of the two polarisations.
g, B0, ep, bb, eps = sp.symbols("gamma B0 e b eps", real=True)
B0 = sp.symbols("B0", positive=True)


def quad(Ee, Bsq, EB):
    S = (eps**2 * Ee**2 - Bsq) / 2
    Lm = sp.cosh(g) * S + sp.sinh(g) * sp.sqrt(S**2 + EB**2)
    return sp.simplify(sp.diff(Lm, eps, 2).subs(eps, 0) / 2)


# e parallel to B0, wave vector and b across B0.
par = quad(ep, B0**2 + eps**2 * bb**2, eps * ep * (B0))
check(zero((par - (sp.exp(g) * ep**2 - sp.exp(-g) * bb**2) / 2).rewrite(sp.exp)), "n_par=e^gamma")
# e across B0, b parallel to B0.
perp = quad(ep, (B0 + eps * bb)**2, 0)
check(zero((perp - sp.exp(-g) * (ep**2 - bb**2) / 2).rewrite(sp.exp)), "n_perp=1")

# 7. Without the F^2 term: beta<0, gamma<0 has nonnegative energy (a healthy scalar).
be, ga = sp.symbols("beta gamma", negative=True)
P = sp.cos(k * x)
ax1 = -sp.diff(P, x) / ga  # constraint a = -grad(pi)/gamma
dens = -P**2 / (2 * be) - P * sp.diff(ax1, x) + ga * ax1**2 / 2
m = sp.integrate(sp.expand(dens.subs(k, 1)), (x, 0, 2 * sp.pi)) / (2 * sp.pi)
check(zero(m + 1 / (4 * be) + 1 / (4 * ga)), "scalar member energy")
check(m.subs({be: -1, ga: -1}) > 0, "scalar member bounded")

# 8. Second round. Flux-reading witness 2: f = F U + l^2 [projected J + (U.d)F U].
eta = sp.diag(-1, 1, 1, 1)
beta = sp.symbols("w", real=True)
U = sp.Matrix([1, beta, 0, 0]) / sp.sqrt(1 - beta**2)
Ul = eta * U


def antisym(tag):
    m = sp.zeros(4)
    for i in range(4):
        for j in range(i + 1, 4):
            m[i, j] = sp.Symbol(f"{tag}{i}{j}")
            m[j, i] = -m[i, j]
    return m


dF = [eta * antisym(f"d{a}_") for a in range(4)]  # d_a F^m_n
J = sp.Matrix(sp.symbols("J0:4"))
K_U = (sp.eye(4) + U * Ul.T) * J + sum((U[a] * dF[a] * U for a in range(4)), sp.zeros(4, 1))
check(zero((Ul.T * K_U)[0]), "extra force is orthogonal to U when U is not differentiated")
# Negative control: (U.d)(F U) keeps F.a, which is not orthogonal to U.
F = eta * antisym("F")
acc = sp.Matrix([0, 0, 1, 0])  # orthogonal to U
check((Ul.T * F * acc)[0] != 0, "differentiating U would break f.U = 0")

# Witness 1 breaks action-reaction: q at rest at the origin, Q at distance d on y, speed u on x.
u1, g1 = sp.symbols("u g", real=True)
gm = 1 / sp.sqrt(1 - u1**2)
ex, ey, ez = sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])
E_Q = -gm * ey  # field of Q at q, units qQ/(4 pi d^2) = 1
E_q = ey
vel = u1 * ex
F_on_q = E_Q + g1 * vel.cross(E_Q)
F_on_Q = E_q - g1 * vel.cross(E_q)
total = F_on_q + F_on_Q
check(zero(total[2] + g1 * u1 * (gm + 1)), "transverse momentum is not balanced")
check(zero(total[2].subs(g1, 0)), "Maxwell control")

# 9. V(A^2) witness: units M = 1.
X, ph, am = sp.symbols("X phi a", real=True)
V = 2 * X - sp.log(sp.cosh(X))
V1 = sp.diff(V, X)
XX = am**2 - ph**2
on = lambda e_: e_.subs(X, XX)
check(zero(on(V) + 2 * ph**2 * on(V1) - ((on(V) - XX * on(V1)) + on(V1) * (am**2 + ph**2))), "energy identity")
lhs = sp.diff(2 * ph * on(V1), ph)
check(zero(lhs - (2 * on(V1) - 4 * ph**2 * on(sp.diff(V, X, 2)))), "constraint slope")
# V - X V' has derivative -X V'' = X sech^2 X: minimum 0 at X = 0.
check(zero(sp.diff(V - X * V1, X) - X / sp.cosh(X)**2) and (V - X * V1).subs(X, 0) == 0, "concavity bound")
check(sp.series(V, X, 0, 4).removeO() == 2 * X - X**2 / 2, "analytic, massive, not quadratic")

print("R226 independent review checks ok")

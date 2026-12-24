"""R286/F03: relativistic identity at a point and countermodels (exact)."""
import sympy as sp

c = sp.symbols("c", positive=True)
eta = sp.diag(-1, 1, 1, 1)
# a moving point: gamma = 5/4 for speed 3c/5 along x
u_up = sp.Matrix([sp.Rational(5, 4) * c, sp.Rational(3, 4) * c, 0, 0])
u_dn = eta * u_up
assert (u_up.T * u_dn)[0] == -c**2

# derivative data d_nu u_mu with u^mu d_nu u_mu = 0
free = sp.symbols("m0:16")
M = sp.Matrix(4, 4, free)  # M[nu, mu]
cons = [sum(u_up[m] * M[n, m] for m in range(4)) for n in range(4)]
sol = sp.solve(cons, [M[n, 0] for n in range(4)], dict=True)[0]
M = M.subs(sol)
n, T, h = sp.symbols("n T h", positive=True)
dn = sp.Matrix(sp.symbols("dn0:4"))
ds = sp.Matrix(sp.symbols("s0:4"))
dh = sp.Matrix(sp.symbols("h0:4"))
dp = n * dh - n * T * ds
D = lambda g: (u_up.T * g)[0]
acc = sp.Matrix([sum(u_up[v] * M[v, m] for v in range(4)) for m in range(4)])
# Euler: (eps+p) a/c^2 + (dp + u Dp / c^2) = 0, with eps+p = n h
euler = [n * h * acc[m] / c**2 + dp[m] + u_dn[m] * D(dp) / c**2 for m in range(4)]
# number conservation plus first law gives D sigma = 0
ds = ds.subs(ds[0], sp.solve(D(ds), ds[0])[0])
dp = n * dh - n * T * ds
euler = [n * h * acc[m] / c**2 + dp[m] + u_dn[m] * D(dp) / c**2 for m in range(4)]
# i_u d(h u)
iud = sp.Matrix([sum(u_up[v] * (dh[v] * u_dn[m] + h * M[v, m]
                                - dh[m] * u_dn[v] - h * M[m, v]) for v in range(4))
                 for m in range(4)])
for m in range(4):
    diff = iud[m] - c**2 * T * ds[m] - (c**2 / n) * euler[m]
    assert sp.cancel(sp.together(diff)) == 0, m
# negative control: without the factor h (u alone) the identity fails
iu_u = sp.Matrix([sum(u_up[v] * (M[v, m] - M[m, v]) for v in range(4)) for m in range(4)])
assert any(sp.cancel(sp.together(iu_u[m] - (c**2 / n) * euler[m] / h)) != 0 for m in range(4))

# rotating, expanding radiation gas (p = eps/3, c_s^2 = c^2/3) at a point at rest
al, Om = sp.symbols("alpha Omega", nonzero=True)
grad_u = sp.Matrix([[al, -Om], [Om, al]])  # [i, j] = d_j u_i
dlnn = -grad_u.trace()
dlnh = dlnn / 3
curl_u = grad_u[1, 0] - grad_u[0, 1]
curl_a = -curl_u * dlnh  # a = -c^2 d ln h - u D ln h, with u_i = 0
assert sp.simplify(curl_a - sp.Rational(4, 3) * al * Om) == 0
# agrees with conservation of h u: h ~ A^(-1/3), circulation of hu = 2 Om A h0
assert sp.simplify((2 * al / 3) * (2 * Om) - curl_a) == 0

# baroclinic at rest: -c^2 loop dp / n with n = 1+x, p = 1+y on the unit square
x, y = sp.symbols("x y")
w = 1 / (1 + x)
rate = -(sp.integrate(w.subs(x, 1), (y, 0, 1)) - sp.integrate(w.subs(x, 0), (y, 0, 1)))
assert rate == sp.Rational(1, 2)

# anisotropic stress at rest: inertia (mu + pi/c^2) a = -div pi, pi_xy = k x^2
k, mu = sp.symbols("k mu", positive=True)
pi = sp.Matrix([[0, k * x**2], [k * x**2, 0]])
div = sp.Matrix([sp.diff(pi[i, 0], x) + sp.diff(pi[i, 1], y) for i in range(2)])
a = -(mu * sp.eye(2) + pi / c**2).inv() * div
curl = sp.simplify((sp.diff(a[1], x) - sp.diff(a[0], y)).subs(x, 0))
assert sp.simplify(curl + 2 * k / mu) == 0

# charged fluid: i_u dA = -F_{mu nu} u^nu (sign check)
J = sp.Matrix(4, 4, sp.symbols("j0:16"))  # J[nu, mu] = d_nu A_mu
Fm = J - J.T
iudA = sp.Matrix([sum(u_up[v] * (J[v, m] - J[m, v]) for v in range(4)) for m in range(4)])
assert sp.expand(iudA + Fm * u_up) == sp.zeros(4, 1)

# two branches: eps = n m c^2 + 3p/2 with n = 1+x, p = 1+y is neither isentropic nor eps(p)
mc2 = sp.symbols("mc2", positive=True)
nn, pp = 1 + x, 1 + y
eps = nn * mc2 + sp.Rational(3, 2) * pp
ax, ay = -sp.diff(pp, x) / (eps + pp), -sp.diff(pp, y) / (eps + pp)
assert sp.simplify(sp.diff(ay, x) - sp.diff(ax, y)) != 0
hn = (eps + pp) / nn
vx, vy = hn * ax + sp.diff(hn, x), hn * ay + sp.diff(hn, y)
circ = (sp.integrate(vx.subs(y, 0), (x, 0, 1)) + sp.integrate(vy.subs(x, 1), (y, 0, 1))
        - sp.integrate(vx.subs(y, 1), (x, 0, 1)) - sp.integrate(vy.subs(x, 0), (y, 0, 1)))
assert sp.simplify(circ - sp.Rational(1, 2)) == 0
# the weight of the barotropic branch differs from the enthalpy per particle
n_, p_ = sp.symbols("n_ p_", positive=True)
f_ = p_**sp.Rational(1, 4)          # p = eps/3
h_ = 4 * p_ / n_
assert sp.simplify(sp.diff(sp.log(f_), p_) - 1 / (4 * p_)) == 0
assert sp.simplify(sp.diff(h_ / f_, n_)) != 0
# particle destruction at rate lam, uniform eps and p, rigid rotation at this instant
lam, hh, Om = sp.symbols("lam h Omega", positive=True)
Dn = -lam * sp.Symbol("n")
Dh = -hh * Dn / sp.Symbol("n")      # h = (eps+p)/n with eps, p fixed
assert Dh == lam * hh
ux, uy = -Om * y, Om * x
circ = sp.integrate((sp.diff(uy, x) - sp.diff(ux, y)) * Dh, (x, 0, 1), (y, 0, 1))
assert circ == 2 * lam * hh * Om

# MVL: fixed loop in a uniform stream with shear, uniform thermodynamic state
V, k = sp.symbols("V k", positive=True)
vx, vy = V, k * x**2
gam = 1 / sp.sqrt(1 - (vx**2 + vy**2) / c**2)
om = sp.diff(gam * vy, x) - sp.diff(gam * vx, y)
fx, fy = om * vy, -om * vx                      # v x omega
rate = (sp.diff(fy, x) - sp.diff(fx, y)).subs(x, 0)
g0 = 1 / sp.sqrt(1 - V**2 / c**2)
assert sp.simplify(rate + 2 * k * V * g0) == 0
# second model: no weight of eps alone or p alone; the weight eps+p does at that instant
e_, p_ = sp.symbols("e_ p_", positive=True)
W = sp.Function("W")
assert sp.simplify(sp.diff(W(e_) / (e_ + p_), e_) * (e_ + p_)**2 - (sp.diff(W(e_), e_) * (e_ + p_) - W(e_))) == 0
assert sp.diff(W(p_) / (e_ + p_), e_) != 0
ep = (1 + x) * mc2 + sp.Rational(3, 2) * (1 + y) + (1 + y)
ax, ay = -sp.diff(1 + y, x) / ep, -sp.diff(1 + y, y) / ep
assert sp.simplify(sp.diff(ep * ay, x) - sp.diff(ep * ax, y)) == 0

print("PASS F03")

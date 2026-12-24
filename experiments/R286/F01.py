"""R286/F01: circulation balance, sufficient premises and countermodels (exact)."""
import sympy as sp

t, x, y, z, a, b, c0 = sp.symbols("t x y z a b c0", real=True)
X = (x, y, z)


def adv(u, v):
    return [sum(u[j] * sp.diff(v[i], X[j]) for j in range(3)) for i in range(3)]


def grad(f):
    return [sp.diff(f, xi) for xi in X]


def curl(v):
    return [sp.diff(v[2], y) - sp.diff(v[1], z),
            sp.diff(v[0], z) - sp.diff(v[2], x),
            sp.diff(v[1], x) - sp.diff(v[0], y)]


def loopint(form, curve, s, s0, s1):
    """Integral of form.dx along curve(s)."""
    sub = dict(zip(X, curve))
    f = sum(sp.sympify(form[i]).subs(sub, simultaneous=True) * sp.diff(curve[i], s) for i in range(3))
    return sp.integrate(sp.simplify(f), (s, s0, s1))


def square(form, x0=0, x1=1, y0=0, y1=1):
    """Counterclockwise rectangle in z=0."""
    s = sp.Symbol("s")
    return sp.simplify(
        loopint(form, (s, y0, 0), s, x0, x1) + loopint(form, (x1, s, 0), s, y0, y1)
        - loopint(form, (s, y1, 0), s, x0, x1) - loopint(form, (x0, s, 0), s, y0, y1))


# 1. Kinematic identity: (d/dt)(u.dx) carried by u is (Du/Dt).dx + d(|u|^2/2).
u = [sp.Function(n)(t, x, y, z) for n in ("u", "v", "w")]
acc = [sp.diff(u[i], t) + adv(u, u)[i] for i in range(3)]
lie = [sp.diff(u[i], t) + adv(u, u)[i] + sum(u[j] * sp.diff(u[j], X[i]) for j in range(3))
       for i in range(3)]
ke = sum(ui**2 for ui in u) / 2
assert all(sp.simplify(lie[i] - acc[i] - grad(ke)[i]) == 0 for i in range(3))

# 2. Pressure of density alone: (grad P(rho))/rho = grad h.
rho = sp.Function("rho")(x, y, z)
P = sp.Function("P")
h = sp.Function("h")
lhs = [g / rho for g in grad(P(rho))]
assert all(sp.simplify(c) == 0 for c in curl(lhs))

# 3. Baroclinic countermodel (BAR): rho=1+x, p=1+y at rest.
acc3 = [-g / (1 + x) for g in grad(1 + y)]
assert square(acc3) == sp.Rational(1, 2)
# negative control: with p a function of rho the rate is zero
assert square([-g / (1 + x) for g in grad((1 + x)**2)]) == 0

# 4. Friction countermodel (ISP): decaying shear, incompressible, uniform pressure.
nu = sp.symbols("nu", positive=True)
us = [0, sp.sin(x) * sp.exp(-nu * t), 0]
res = [sp.diff(us[i], t) + adv(us, us)[i] - nu * sum(sp.diff(us[i], q, 2) for q in X)
       for i in range(3)]
assert all(sp.simplify(r) == 0 for r in res)
disp = sp.integrate(sp.sin(x) * sp.exp(-nu * t), (t, 0, t))  # y displacement
s = sp.Symbol("s")
L = sp.pi
x1, x2 = 0, sp.pi / 2
gamma = (loopint(us, (s, disp.subs(x, s), 0), s, x1, x2)
         + loopint(us, (x2, disp.subs(x, x2) + s, 0), s, 0, L)
         - loopint(us, (s, disp.subs(x, s) + L, 0), s, x1, x2)
         - loopint(us, (x1, disp.subs(x, x1) + s, 0), s, 0, L))
assert sp.simplify(gamma - L * sp.exp(-nu * t)) == 0
assert sp.diff(gamma, t) != 0

# 5. Force without a potential (PTF).
assert square([-y, x, 0]) == 2
# multivalued potential: force e_phi/r is curl free, rate 2*pi round the axis
phi = sp.Symbol("phi")
f = [-y / (x**2 + y**2), x / (x**2 + y**2), 0]
assert all(sp.simplify(c) == 0 for c in curl(f))
assert loopint(f, (sp.cos(phi), sp.sin(phi), 0), phi, 0, 2 * sp.pi) == 2 * sp.pi

# 6. Coriolis force, and the quantity that is conserved instead.
Om = sp.symbols("Omega", real=True)
v = [x, y, 0]
cor = [2 * Om * v[1], -2 * Om * v[0], 0]
dGamma = square(cor)
assert dGamma == -4 * Om
rate_A = sp.integrate(sp.diff(v[0], x) + sp.diff(v[1], y), (x, 0, 1), (y, 0, 1))
assert rate_A == 2 and sp.simplify(dGamma + 2 * Om * rate_A) == 0

# 7. Magnetic force: (d/dt + L_u)(u + qA/m).dx is exact.
A = [sp.Function(n)(t, x, y, z) for n in ("Ax", "Ay", "Az")]
ph = sp.Function("ph")(t, x, y, z)
q = sp.Symbol("q")
E = [-sp.diff(ph, X[i]) - sp.diff(A[i], t) for i in range(3)]
B = curl(A)
cross = lambda p, r: [p[1] * r[2] - p[2] * r[1], p[2] * r[0] - p[0] * r[2], p[0] * r[1] - p[1] * r[0]]
force = [q * (E[i] + cross(u, B)[i]) for i in range(3)]


def lie1(w):
    return [sp.diff(w[i], t) + adv(u, w)[i] + sum(w[j] * sp.diff(u[j], X[i]) for j in range(3))
            for i in range(3)]


LA = lie1([q * A[i] for i in range(3)])
total = [force[i] + grad(ke)[i] + LA[i] for i in range(3)]  # a replaced by the force
expect = grad(ke - q * ph + q * sum(u[j] * A[j] for j in range(3)))
assert all(sp.simplify(sp.expand((total[i] - expect[i]).doit())) == 0 for i in range(3))

# 8. A loop not carried by the fluid (MVL): steady vortex translated at speed 1.
core = 1 + (x - t)**2 + y**2
uv = [1 - y / core, (x - t) / core, 0]
# u is an exact Euler flow: acceleration is the gradient of a radial function
ac = [sp.diff(uv[i], t) + adv(uv, uv)[i] for i in range(3)]
assert all(sp.simplify(c) == 0 for c in curl(ac))
assert sp.simplify(sp.diff(uv[0], x) + sp.diff(uv[1], y)) == 0
# fixed unit circle: at t=0 it surrounds the core, far away it surrounds none
fixed0 = loopint([sp.sympify(c).subs(t, 0) for c in uv], (sp.cos(phi), sp.sin(phi), 0), phi, 0, 2 * sp.pi)
assert fixed0 == sp.pi
vort = curl(uv)[2]
assert sp.simplify(vort - 2 / core**2) == 0  # vorticity decays, so circulation at t->oo is 0

# 9. MVL half (a): u = v/c, loop carried with u; D_t u = (1-c)(u.grad)u + exact
cc = sp.Symbol("c")
uu = [y, x**2, 0]
assert sp.simplify(square([(1 - cc) * q for q in adv(uu, uu)])) == 1 - cc

print("PASS F01")

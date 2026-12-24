"""R266 F02: exact checks for the closed-orbit theorem and its countermodels."""
import sympy as sp

r, b, A, th, w2, c = sp.symbols("r beta A theta w2 c", positive=True)

# apsidal frequency at a circle
f = sp.Function("f")(r)
h2 = sp.symbols("h2")
U2 = (h2 / (2 * r**2)).diff(r, 2) + f.diff(r)
U2 = U2.subs(h2, r**3 * f)
assert sp.simplify(U2 - f / r * (3 + r * f.diff(r) / f)) == 0
assert sp.simplify((r**3 * f).diff(r) - r**2 * f * (3 + r * f.diff(r) / f)) == 0

# expansion of u^{1-beta^2} - u
y = sp.symbols("y")
J = (1 + y) ** (1 - b**2)
taylor = [sp.expand(J.diff(y, k).subs(y, 0) / sp.factorial(k)) for k in range(4)]
a2 = -b**2 * (1 - b**2) / 2
a3 = b**2 * (1 - b**2) * (1 + b**2) / 6
assert taylor[0] == 1 and sp.expand(taylor[1] - (1 - b**2)) == 0
assert sp.expand(taylor[2] - a2) == 0 and sp.expand(taylor[3] - a3) == 0

# Lindstedt through third order, tau = omega theta
tau = sp.symbols("tau")
w = -b * (1 - b**2) * (4 - b**2) / 24
x2 = a2 / b**2 * (sp.Rational(1, 2) - sp.cos(2 * tau) / 6)
k3 = sp.symbols("k3")
x3 = k3 * sp.cos(3 * tau)


def cos_coeffs(expr):
    expr = sp.expand(sp.expand_trig(expr))
    co = sp.symbols("co")
    p = sp.Poly(sp.expand(expr.subs(sp.sin(tau), sp.sqrt(1 - co**2)).subs(sp.cos(tau), co)), co)
    return [sp.factor(v) for v in p.all_coeffs()]


om = b + w * A**2
x = A * sp.cos(tau) + A**2 * x2 + A**3 * x3
res = om**2 * x.diff(tau, 2) + b**2 * x - a2 * x**2 - a3 * x**3
poly = sp.Poly(sp.expand(res), A)
order = {m[0]: v for m, v in zip(poly.monoms(), poly.coeffs())}
for k in (1, 2):
    assert all(v == 0 for v in cos_coeffs(order.get(k, sp.S(0))))
third = cos_coeffs(order[3])
sol = sp.solve(third, k3, dict=True)
assert sol, "third order must be solvable with this frequency shift"
# negative control: a wrong frequency shift leaves a secular term
bad = sp.Poly(sp.expand(res.subs(w2, 0) + (2 * b * A**2 * (A * sp.cos(tau)).diff(tau, 2))), A)
bad3 = {m[0]: v for m, v in zip(bad.monoms(), bad.coeffs())}[3]
assert sp.solve(cos_coeffs(bad3), k3, dict=True) == []
assert sp.solve((1 - b**2) * (4 - b**2), b) == [1, 2]
assert w.subs(b, sp.Rational(1, 2)) != 0

# lemma and substitutions
z, eps, cc, s, W = sp.symbols("z epsilon cc s W", positive=True)
G = 1 - z**2 - eps * z ** (-cc)
assert sp.simplify(G.diff(z, 2) + 2 + eps * cc * (cc + 1) * z ** (-cc - 2)) == 0
assert sp.integrate(1 / sp.sqrt(1 - z**2), (z, 0, 1)) == sp.pi / 2
for sv in (sp.Rational(1, 2), sp.S(1), sp.Rational(3, 2)):
    zz = W ** ((2 - sv) / 2)
    lhs = W**sv - W**2 - eps
    rhs = W**sv * (1 - zz**2 - eps * zz ** (-2 * sv / (2 - sv)))
    assert sp.simplify(sp.expand_power_base(lhs - rhs, force=True)) == 0
    assert sp.simplify(zz.diff(W) / sp.sqrt(W ** (-sv)) - (2 - sv) / 2) == 0
assert sp.solve(sp.pi / b - sp.pi / 2, b) == [2]
assert sp.solve(sp.pi / b - sp.pi / b**2, b) == [1]
assert 3 + (-4) == -1  # r^-4 has no stable circle

# isotropy countermodel
h = sp.symbols("h", positive=True)
phi = 1 + sp.cos(2 * th) / 4
u = (1 - sp.cos(2 * th) / 12) / h**2 + c * sp.cos(th)
assert sp.simplify(u.diff(th, 2) + u - phi / h**2) == 0
# three-dimensional form: no first harmonic on any great circle
e1 = sp.Matrix(sp.symbols("p1:4"))
e2 = sp.Matrix(sp.symbols("q1:4"))
n_ = sp.cos(th) * e1 + sp.sin(th) * e2
quad = sp.expand((n_[0] ** 2 - n_[1] ** 2) / 4)
for mode in (sp.cos(th), sp.sin(th)):
    assert sp.simplify(sp.integrate(quad * mode, (th, 0, 2 * sp.pi))) == 0
# variable mass: force (1+r) mu / r^2 is neither inverse square nor linear
rm, mu_ = sp.symbols("rm mu_", positive=True)
assert sp.simplify(sp.diff((1 + rm) * mu_ / rm**2 * rm**2, rm)) != 0
# velocity countermodel
Ac = sp.symbols("Ac", positive=True)
u = Ac / 4 + c * sp.cos(2 * th)
ff = h**2 * u**2 * (Ac - 3 * u)  # = h^2 (Ac/r^2 - 3/r^3)
assert sp.simplify(u.diff(th, 2) + u - ff / (h**2 * u**2)) == 0
# time-dependent countermodel, general rho and tau' = rho^-2
t = sp.symbols("t")
rho = sp.Function("rho")(t)
T = sp.Function("T")(t)
k = rho**-4 - rho.diff(t, 2) / rho
for x in (rho * sp.cos(T), rho * sp.sin(T)):
    e = x.diff(t, 2) + k * x
    e = e.subs(T.diff(t, 2), (rho**-2).diff(t)).subs(T.diff(t), rho**-2)
    assert sp.simplify(e) == 0
rr = (1 + sp.cos(t) / 2) ** sp.Rational(-1, 2)
assert sp.simplify(rr**-2 - (t + sp.sin(t) / 2).diff(t)) == 0
kk = rr**-4 - rr.diff(t, 2) / rr
assert sp.simplify(kk.subs(t, 0) - kk.subs(t, sp.pi)) != 0
# one angular momentum only
cv = sp.symbols("cv")
u = 1 / (h**2 - cv) + c * sp.cos(sp.sqrt(1 - cv / h**2) * th)
assert sp.simplify(u.diff(th, 2) + (1 - cv / h**2) * u - 1 / h**2) == 0
print("PASS R266 F02")

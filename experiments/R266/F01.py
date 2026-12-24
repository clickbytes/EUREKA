"""R266 F01: exact checks for Kepler's laws and the converse from conics."""
import sympy as sp

t = sp.symbols("t", real=True)
mu, g, c, k, M = sp.symbols("mu g c k M", positive=True)
X = sp.Matrix([sp.Function(n)(t) for n in "xyz"])
V = X.diff(t)
r = sp.sqrt(X.dot(X))
h = X.cross(V)


def on(expr, acc):
    return expr.subs({V[i].diff(t): acc[i] for i in range(3)})


def zero(vec):
    return all(sp.simplify(e) == 0 for e in vec)


# radial acceleration (any scalar) keeps h; uniform field, drag and v x (v x x) do not
lam = sp.Function("lam")(X[0], X[1], V[2], t)
assert zero(on(h.diff(t), lam * X))
kepler = -mu * X / r**3
assert zero(on(h.diff(t), kepler + sp.Matrix([0, 0, g])) - X.cross(sp.Matrix([0, 0, g])))
assert not zero(on(h.diff(t), kepler + sp.Matrix([0, 0, g])))
assert zero(on(h.diff(t), kepler - g * V) + g * h)
S = sp.Function("W")(r)
grad = sp.Matrix([S.diff(X[i]) for i in range(3)])
acc = -grad + c * V.cross(V.cross(X))
assert zero(on(h.diff(t), acc) - c * X.dot(V) * h)
assert sp.simplify(on((V.dot(V) / 2 + S).diff(t), acc)) == 0

# sphere: area rate over conserved angular momentum is not constant
q = sp.symbols("q")
assert sp.simplify((1 - sp.cos(q)) / sp.sin(q) ** 2 - 1 / (1 + sp.cos(q))) == 0
assert sp.diff(1 / (1 + sp.cos(q)), q) != 0

# converse: along a = lam x, r'' = h^2/r^3 + lam r
L = sp.Function("L")(t)
rdd = on(r.diff(t, 2), L * X)
assert sp.simplify(rdd - (h.dot(h) / r**3 + L * r)) == 0
# focus conic r = al + b.x then gives -lam r^3 = h^2/al
al, H, R, lm = sp.symbols("al H R lm")
sol = sp.solve(sp.Eq(H**2 / R**3 + lm * R, lm * (R - al)), lm)
assert sol == [-H**2 / (al * R**3)]
# negative control: Hooke ellipses centred at O are not focus conics
A, B = sp.symbols("A B", positive=True)
rad = sp.sqrt(A**2 * sp.cos(t) ** 2 + B**2 * sp.sin(t) ** 2)
a0, b1, b2 = sp.symbols("a0 b1 b2")
eqs = [(rad - a0 - b1 * A * sp.cos(t) - b2 * B * sp.sin(t)).subs({A: 2, B: 1, t: s})
       for s in (0, sp.pi / 2, sp.pi, 3 * sp.pi / 2)]
assert sp.solve(eqs, [a0, b1, b2], dict=True) == []

# two dimensions, no central force: a = -g xhat + tau that
rr_, u_, w_ = sp.symbols("rr_ u_ w_")
g_, ta, gr, gq, gt, tr, tq, tt = sp.symbols("g_ ta gr gq gt tr tq tt")
ud, wd = -g_ + w_**2 / rr_, ta - u_ * w_ / rr_
D = g_ * w_ + ta * u_
lam_ = -w_**2 / (rr_ * D)
lamd = -lam_ * ta / w_
# both components of beta' = 0, beta = (1 + lam w) xhat - lam u that
assert sp.simplify(lamd * w_ + lam_ * wd + lam_ * u_ * w_ / rr_) == 0
assert sp.simplify(-(lamd * u_ + lam_ * ud) + (1 + lam_ * w_) * w_ / rr_) == 0
Dd = ((gt + gr * u_ + gq * w_ / rr_) * w_ + g_ * wd
      + (tt + tr * u_ + tq * w_ / rr_) * u_ + ta * ud)
E2 = sp.expand(sp.cancel(3 * ta * D * rr_ - 3 * u_ * w_ * D - rr_ * w_ * Dd))
# same content as lam'/lam = -ta/w
logd = 2 * wd / w_ - u_ / rr_ - Dd / D
assert sp.simplify((logd + ta / w_) * w_ * D * rr_ - E2) == 0
cf = sp.Poly(E2, u_, w_).as_expr()
assert sp.Poly(cf, u_, w_).coeff_monomial(u_) == 3 * rr_ * ta**2
left = sp.expand(cf.subs({ta: 0, tr: 0, tq: 0, tt: 0}))
assert sp.expand(left + (2 * g_ + rr_ * gr) * u_ * w_**2 + gq * w_**3 + rr_ * gt * w_**2) == 0

# third law: Kepler ellipse, T = 2 pi a b / h with b^2 = a p and p = h^2/mu
a, hh = sp.symbols("a hh", positive=True)
T = 2 * sp.pi * a * sp.sqrt(a * hh**2 / mu) / hh
assert sp.simplify(T**2 - 4 * sp.pi**2 * a**3 / mu) == 0
# scaling of r^n
n, l, s = sp.symbols("n l s", positive=True)
assert sp.simplify(l * l ** (n - 1) - l**n) == 0  # both sides of the scaled law carry l^n
assert sp.solve(sp.Rational(3, 2) - (1 - n) / 2, n) == []  # positive n never
m = sp.symbols("m")
assert sp.solve(sp.Rational(3, 2) - (1 - m) / 2, m) == [-2]
# relativistic circle: gamma v^2 = mu/r
v, rr = sp.symbols("v rr", positive=True)
gam = 1 / sp.sqrt(1 - v**2 / c**2)
ratio = ((2 * sp.pi * rr / v) ** 2 * mu / (4 * sp.pi**2 * rr**3)).subs(mu, gam * v**2 * rr)
assert sp.simplify(ratio - gam) == 0
# literal mu/r^2 pull on the hyperbolic plane: radial over angular frequency squared
x, hc = sp.symbols("x hc", positive=True)
S_, C_ = sp.sinh(x), sp.cosh(x)
force = hc**2 * C_ / S_**3 - mu / x**2
h2c = mu * S_**3 / (C_ * x**2)
beta2 = (-force.diff(x)).subs(hc, sp.sqrt(h2c)) / (h2c / S_**4)
assert sp.simplify((beta2 - (3 * C_**2 - S_**2 - 2 * C_ * S_ / x)).rewrite(sp.exp)) == 0
ser = sp.series(3 * C_**2 - S_**2 - 2 * C_ * S_ / x, x, 0, 4).removeO()
assert sp.expand(ser - 1 - sp.Rational(2, 3) * x**2) == 0
assert sp.simplify(4 * sp.pi**2 * S_**4 / h2c - 4 * sp.pi**2 * x**2 * S_ * C_ / mu) == 0
# sphere: two-focus conic d1 + d2 = s gives cot r = A + B cos(th)
ss, cf, rho, ang = sp.symbols("ss cf rho ang")
cot_r = (sp.sin(cf) * sp.cos(ang) - sp.sin(ss)) / (sp.cos(ss) - sp.cos(cf))
eq = (sp.cos(ss) * sp.cos(rho) + sp.sin(ss) * sp.sin(rho)) - (sp.cos(rho) * sp.cos(cf) + sp.sin(rho) * sp.sin(cf) * sp.cos(ang))
assert sp.simplify(eq.subs(sp.cos(rho), cot_r * sp.sin(rho))) == 0
print("PASS R266 F01")

"""R266 FR45: the reviewer's own exact checks. No import of the author's code."""
import sympy as sp

# 1. Apsidal angle to second order, by the inverse-potential method (not Lindstedt).
# u''+u=u^(1-b^2), u=1+y, is y''=-W'(y). Put W=b^2 s^2/2 and invert to y(s).
# Then Phi = (pi/b) <dy/ds> averaged over s=A sin(phase).
b = sp.symbols("b", positive=True)
y, s, A, c2, c3 = sp.symbols("y s A c2 c3")
n = 2 - b**2
ff = lambda m, k: sp.prod([m - i for i in range(k)]) / sp.factorial(k)
W = sum((ff(sp.Integer(2), k) / 2 - ff(n, k) / n) * y**k for k in (2, 3, 4))
assert sp.simplify(W.coeff(y, 2) - b**2 / 2) == 0
ys = s + c2 * s**2 + c3 * s**3
res = sp.expand(W.subs(y, ys) - b**2 * s**2 / 2)
sol2 = sp.solve(sp.factor(res.coeff(s, 3)), c2)[0]
sol3 = sp.solve(sp.factor(res.coeff(s, 4).subs(c2, sol2)), c3)[0]
corr = sp.factor(3 * sol3 * A**2 / 2)          # <s^2> = A^2/2
assert sp.simplify(corr - (1 - b**2) * (4 - b**2) * A**2 / 24) == 0
assert set(sp.solve(corr.subs(A, 1), b)) == {1, 2}
assert corr.subs({A: 1, b: sp.Rational(1, 2)}) != 0   # negative control

# 2. Converse from conics in TWO dimensions, no central force assumed.
# a = -g rhat + tau that, g and tau functions of (r, angle, t); u, w velocity components.
r, u, w = sp.symbols("r u w")
g, tau, gr, gq, gt, tr, tq, tt, lam, lamd = sp.symbols("g tau gr gq gt tr tq tt lam lamd")
udot, wdot = -g + w**2 / r, tau - u * w / r
# focus conic: b = rhat - lam J v is constant, J v = u that - w rhat
br_dot = lamd * w + lam * wdot + (lam * u) * w / r
bq_dot = -(lamd * u + lam * udot) + (1 + lam * w) * w / r
sol = sp.solve([br_dot, bq_dot], [lam, lamd], dict=True)[0]
assert sp.simplify(sol[lam] + w**2 / (r * (g * w + tau * u))) == 0
D = g * w + tau * u
gdot = gt + gr * u + gq * w / r
taudot = tt + tr * u + tq * w / r
Ddot = gdot * w + g * wdot + taudot * u + tau * udot
# lam(state) differentiated must equal the solved lam-dot
resid = 2 * wdot / w - u / r - Ddot / D - sol[lamd] / sol[lam]
poly = sp.Poly(sp.expand(sp.cancel(resid * w * D * r)), u, w)
eqs = dict(zip(poly.monoms(), poly.coeffs()))
# A polynomial identity on an open set of (u, w): every coefficient vanishes.
assert eqs[(1, 0)] == 3 * r * tau**2            # so tau = 0 wherever r != 0
rest = {k: sp.expand(v.subs({tau: 0, tr: 0, tq: 0, tt: 0})) for k, v in eqs.items()}
assert rest[(1, 2)] == sp.expand(-(2 * g + r * gr))   # g = mu(angle,t)/r^2
assert rest[(0, 3)] == -gq                            # no angle dependence
assert rest[(0, 2)] == -r * gt                        # no time dependence
assert all(v == 0 for k, v in rest.items() if k not in {(1, 2), (0, 3), (0, 2)})

# 3. Areas need no CLS once the total force is radial (uniform cloud).
X = sp.Matrix(sp.symbols("x1:4", real=True))
R = sp.sqrt(X.dot(X))
mu, k = sp.symbols("mu k", positive=True)
assert sp.simplify(X.cross(-mu * X / R**3 - k * X)) == sp.zeros(3, 1)

# 4. "All bound starts" is empty for a repulsive law: E = v^2/2 + mu/r > 0.
v = sp.symbols("v", nonnegative=True)
rr = sp.symbols("rr", positive=True)
assert (v**2 / 2 + mu / rr).is_positive

# 5. Curved space with a literal 1/r^2 pull, and areas on a sphere.
x = sp.symbols("x", positive=True)
beta2 = -2 * sp.sinh(x) * sp.cosh(x) / x + 3 * sp.cosh(x) ** 2 - sp.sinh(x) ** 2
ser = sp.series(beta2, x, 0, 4).removeO()
assert sp.expand(ser - 1 - sp.Rational(2, 3) * x**2) == 0
assert sp.simplify((1 - sp.cos(x)) / sp.sin(x) ** 2 - 1 / (1 + sp.cos(x))) == 0

# 6. v x h - lam(r) rhat is conserved for radial f only with constant lam = r^2 f.
t = sp.symbols("t")
P = sp.Matrix([sp.Function(c)(t) for c in "abc"])
V = P.diff(t)
rad = sp.sqrt(P.dot(P))
f = sp.Function("f")(rad)
L = sp.Function("L")(rad)
Avec = V.cross(P.cross(V)) - L * P / rad
acc = -f * P / rad
dA = Avec.diff(t).subs({V[i].diff(t): acc[i] for i in range(3)})
want = (rad**2 * f - L) * (P / rad).diff(t) - L.diff(t) * P / rad
assert all(sp.simplify(e) == 0 for e in dA - want)

# 7. Experiment arithmetic. PPN advance factor (2+2g-b)/3 with g=1.
B = sp.symbols("B")
assert sp.solve((4 - B) / 3, B) == [4]
assert sp.solve((4 - B) / 3 - sp.Rational(1, 6), B) == [sp.Rational(7, 2)]
# S2, e=0.884649, advance 12 arcmin: change of power added on top of GR
e = sp.Rational(884649, 10**6)
dgr = 12 * sp.pi / (180 * 60)
conv = dgr * (1 + sp.sqrt(1 - e**2)) / (2 * sp.pi)
lo, hi = [(conv * (sp.Rational(10, 100) + sg * sp.Rational(19, 100))).evalf(20) for sg in (-1, 1)]
assert lo < 0 and sp.Float("2e-4") < hi < sp.Float("2.5e-4")
# Second round (2026-12-24).
# 8. Sphere and hyperbolic plane: the intrinsic two-focus conic d(x,O)+d(x,F2)=2s
# has cot r (or coth r) = A + B cos(theta), the orbit form of mu/sin^2 r.
rs, th, c_, s_ = sp.symbols("rs th c_ s_")
for C, S, sign in ((sp.cos, sp.sin, 1), (sp.cosh, sp.sinh, -1)):
    # law of cosines for d2 = 2s - r
    lhs = C(2 * s_) * C(rs) + sign * S(2 * s_) * S(rs)      # = C(2s - r)
    assert sp.simplify(sp.expand_trig(C(2 * s_ - rs)) - lhs) == 0
    rhs = C(rs) * C(c_) + sign * S(rs) * S(c_) * sp.cos(th)
    cot = sign * (S(c_) * sp.cos(th) - S(2 * s_)) / (C(2 * s_) - C(c_))
    assert sp.simplify((lhs - rhs) - S(rs) * (C(2 * s_) - C(c_)) * (C(rs) / S(rs) - cot)) == 0
    assert sp.simplify(sp.diff(cot, th, 2) + cot - sign * (-S(2 * s_)) / (C(2 * s_) - C(c_))) == 0

# 9. Variable mass F=m(r)a: the pull per unit mass is still the inverse square.
mr = 1 + rr
assert sp.simplify((mr * (-mu / rr**2)) / mr + mu / rr**2) == 0

# 10. On transverse velocities alone (u=0) the pointwise identity leaves dg/dr free.
# The proof therefore needs velocities in an open set, not only a range of speeds.
# This is a remark about the proof, not a countermodel.
at0 = {k: v for k, v in eqs.items() if k[0] == 0}
free = [sp.simplify(v.subs({tau: 0, tq: 0, tt: 0, tr: 0, gq: 0, gt: 0})) for v in at0.values()]
assert all(v == 0 for v in free)
print("PASS R266 review")

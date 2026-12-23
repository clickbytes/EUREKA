"""E-001. Exact algebra for curvature, separation, the added norm and emission."""
import sympy as sp

z, p, v = sp.symbols("z p v", real=True)
m, c, U, a, b, L, mi, mf = sp.symbols("m c U a b L mi mf", positive=True)
offset = sp.symbols("D", real=True)


def equal(x, y):
    residual = sp.simplify(x-y)
    assert residual == 0, residual


f = 1+sp.log(sp.cosh(a*z))/a
H = U*f.subs(z, p*c/U)
equal(H.diff(p, 2).subs(p, 0), a*c**2/U)
equal(H.subs(U, a*m*c**2)-a*m*c**2, m*c**2*sp.log(sp.cosh(p/(m*c))))
for sign in (-1, 1):
    equal(sp.limit(f.diff(z), z, sign*sp.oo), sign)
root, loglaw = sp.sqrt(1+z**2), f.subs(a, 1)
equal(sp.series(loglaw-root, z, 0, 8).removeO(), z**4/24-29*z**6/720)
equal((U*z**4/24).subs(z, p*c/U).subs(U, m*c**2), p**4/(24*m**3*c**2))


def norm(h):
    return h.diff(z)**2+(h-z*h.diff(z))**2


g = sp.Function("f")(z)
equal(norm(g).diff(z), 2*g.diff(z, 2)*((1+z**2)*g.diff(z)-z*g))
equal(norm(root), 1)
equal(sp.series(norm(loglaw)-1, z, 0, 6).removeO(), z**4/12)
free = U+m*b**2*sp.log(sp.cosh(p/(m*b)))
equal(free.diff(p, 2).subs(p, 0), 1/m)
equal(sp.limit(free.diff(p), p, sp.oo), b)
for final, expected in ((1, 1), (2, 0), (3, -1)):
    before = free.subs({U: 3, m: 2, b: 1})
    after = free.subs({U: 2, m: final, b: 1})
    equal((before-after).subs(p, 0), 1)
    equal(1/before.diff(p, 2).subs(p, 0)-1/after.diff(p, 2).subs(p, 0), expected)
gamma = 1/sp.sqrt(1-(v/c)**2)
light = sum(gamma*L*(1+sign*v/c)/2 for sign in (-1, 1))
equal(light, gamma*L)
equal(sp.limit(2*(light-L)/v**2, v, 0), L/c**2)
for sign in (-1, 1):
    equal(light.subs(v, sign*sp.Rational(3, 5)*c), 5*L/4)
# With p = gamma m v, (gamma m c^2)^2 is the on-shell energy square.
equal((gamma*m*c**2)**2, m**2*c**4+(gamma*m*v*c)**2)
difference = (offset+gamma*mi*c**2)-(offset+gamma*mf*c**2)
equal(difference.subs(mi, mf+L/c**2), light)
equal(difference.subs({mi: mf+L/c**2, v: 0}), L)
pair = sp.Matrix([L/(2*c), L/(2*c)])+sp.Matrix([L/(2*c), -L/(2*c)])
assert pair == sp.Matrix([L/c, 0])
print("R203/F01 curvature, fourth-order separation, norm and four emission arms PASS")

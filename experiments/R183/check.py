"""R183. Exact spheroid geometry, membrane equilibrium and energy controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


a, b, p, lam = sp.symbols("a b p lam", positive=True)
x, theta = sp.symbols("x theta", real=True)
D = a**2*x**2+b**2*(1-x**2)
ks = a*b/D**sp.Rational(3, 2)
kf = b/(a*sp.sqrt(D))

# F01. A meridian parametrized by colatitude. The normal is outward.
r, z = a*sp.sin(theta), b*sp.cos(theta)
Dt = D.subs(x, sp.cos(theta))
normal = sp.Matrix([-z.diff(theta), r.diff(theta)])/sp.sqrt(Dt)
tangent = sp.Matrix([r.diff(theta), z.diff(theta)])
equal(tangent.dot(tangent), Dt)
equal(normal.dot(tangent), 0)
equal(normal.diff(theta).dot(tangent)/Dt, ks.subs(x, sp.cos(theta)))
equal(normal[0]/r, kf.subs(x, sp.cos(theta)))
equal(ks.subs(x, 1), kf.subs(x, 1))
equal(ks.subs(b, a), 1/a)
equal(kf.subs(b, a), 1/a)
volume = sp.integrate(sp.pi*a**2*(1-x**2)*b, (x, -1, 1))
equal(volume, 4*sp.pi*a**2*b/3)
equal(sp.integrate(2*sp.pi*a*sp.sqrt(D.subs(b, a)), (x, -1, 1)), 4*sp.pi*a**2)
# Reflection across a meridian reverses shear while fixing both diagonals.
shear, m, n = sp.symbols("shear m n", real=True)
N = sp.Matrix([[m, shear], [shear, n]])
reflection = sp.diag(1, -1)
equal(((N+reflection*N*reflection)/2-sp.diag(m, n)).norm(), 0)

# F02. Eliminate the hoop component in the tangential equation.
ns = p*a*sp.sqrt(D)/(2*b)
nf = ns*(2-a**2/D)
equal(ks*ns+kf*nf, p)
equal((1-x**2)*ns.diff(x)-x*(ns-nf), 0)
equal(ns.subs(x, 1), nf.subs(x, 1))
equal((nf/ns).subs({x: 0, b: a/sp.sqrt(2)}), 0)
# Homogeneous correction to the pressure solution and its pole obstruction.
constant = sp.symbols("constant", real=True)
extra = constant*sp.sqrt(D)/(1-x**2)
equal((1-x**2)*extra.diff(x)-x*(1+ks/kf)*extra, 0)
equal(sp.limit((1-x**2)*extra, x, 1, dir="-"), constant*a)

# F03. Area-weighted meridional and hoop branches, both hemispheres.
d = lam**2+(1-lam**2)*x**2
U = 3*p*volume
for tension, integrand in [(ns, d), (nf, 2*d-1)]:
    equal((4*sp.pi*a*sp.sqrt(D)*tension/U).subs(b, a*lam), integrand/(2*lam**2))
prolate = (4*lam**2-1)/(6*lam**2)
oblate = (2*lam**2+1)/(6*lam**2)
equal(sp.integrate(2*d-1, (x, 0, 1))/(2*lam**2), prolate)
equal(sp.integrate(d, (x, 0, 1))/(2*lam**2), oblate)
cut = sp.sqrt((1-3*lam**2)/(3*(1-lam**2)))
equal(d.subs(x, cut), sp.Rational(1, 3))
penalty = (1-3*lam**2)*cut/(3*lam**2)
equal(sp.integrate(1-3*d, (x, 0, cut))/(2*lam**2), penalty)
flat = oblate+penalty

# F04. Crossing derivative at x* for lam=1/2. Smoothing max(A,B) from
# above incurs an error sqrt(delta^2+eps^2)/2 - |delta|/2 <= eps/2.
equal((1-3*d).diff(x).subs({lam: sp.Rational(1, 2), x: sp.Rational(1, 3)}),
      -sp.Rational(3, 2))
eps, gap = sp.symbols("eps gap", positive=True)
equal((gap+eps)**2-(gap**2+eps**2), 2*gap*eps)
equal(sp.limit((sp.sqrt(gap**2+eps**2)-gap)/2, eps, 0, dir="+"), 0)

# F05. Sharp controls, one-sided slopes and scale-free limits.
for expr, ratio, expected in [
        (prolate, 2, sp.Rational(5, 8)),
        (prolate, 1, sp.Rational(1, 2)),
        (oblate, 1, sp.Rational(1, 2)),
        (oblate, 1/sp.sqrt(2), sp.Rational(2, 3)),
        (oblate, 1/sp.sqrt(3), sp.Rational(5, 6)),
        (flat, 1/sp.sqrt(3), sp.Rational(5, 6)),
        (flat, sp.Rational(1, 2), sp.Rational(10, 9))]:
    equal(expr.subs(lam, ratio), expected)
equal(sp.limit(prolate, lam, sp.oo), sp.Rational(2, 3))
equal(sp.limit(lam**2*flat, lam, 0, dir="+"), sp.Rational(1, 6)+1/(3*sp.sqrt(3)))
equal(oblate.diff(lam).subs(lam, 1), -sp.Rational(1, 3))
equal(prolate.diff(lam).subs(lam, 1), sp.Rational(1, 3))
equal(prolate-sp.S.Half, (1-lam**-2)/6)
equal(oblate-sp.S.Half, (lam**-2-1)/6)

print("R183 F01–F05: spheroid geometry, tensions, branch switches and energy limits PASS")

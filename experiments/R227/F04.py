import sympy as sp

r, l, R, k, G, M, a0, d = sp.symbols('r ell R k G M a0 d', positive=True)
lap = lambda f: sp.diff(r**2*sp.diff(f, r), r)/r**2

phi = -G*M*sp.exp(-r/l)/r
assert sp.simplify(lap(phi) - phi/l**2) == 0
flux = 4*sp.pi*r**2*sp.diff(phi, r)
assert sp.simplify(flux - 4*sp.pi*G*M*(1+r/l)*sp.exp(-r/l)) == 0
assert sp.diff(flux, r) != 0

g = sp.sqrt(G*M*a0)/r
assert sp.diff(r**2*g*g, r) == 0 and sp.simplify(r**2*g*g - G*M*a0) == 0

# two-body deep-limit force
m1, m2 = sp.symbols('m1 m2', positive=True)
F = sp.Rational(2, 3)*((m1+m2)**sp.Rational(3, 2) - m1**sp.Rational(3, 2) - m2**sp.Rational(3, 2))
assert sp.simplify(F - F.subs({m1: m2, m2: m1}, simultaneous=True)) == 0
assert sp.limit((F/m2).subs(m1, 1), m2, 0) == 1
assert sp.N(F.subs({m1: 1, m2: 1}) - F.subs({m1: 1, m2: 4})/4) != 0

# linearity: a power-law flux is additive only for exponent one
for p, ok in ((1, True), (2, False), (3, False)):
    h = lambda Q: Q**sp.Rational(1, p)
    assert (sp.simplify(h(3+5) - h(3) - h(5)) == 0) == ok

# compact dimension
x = sp.symbols('x', positive=True)
# Mittag-Leffler: sum 1/(n^2+x^2) = pi coth(pi x)/x
series = sp.summation(1/(sp.Symbol('n', integer=True)**2 + 1), (sp.Symbol('n', integer=True), -sp.oo, sp.oo))
assert sp.N(series - sp.pi*sp.coth(sp.pi), 30).__abs__() < sp.Float('1e-20')
lhs_prefactor = 1/(2*sp.pi*R)**2 * sp.pi*sp.coth(sp.pi*x)/x
assert sp.simplify(lhs_prefactor.subs(x, r/(2*sp.pi*R)) - sp.coth(r/(2*R))/(2*r*R)) == 0
q = sp.symbols('q', positive=True)  # q = exp(-r/R)
assert sp.series((1+q)/(1-q), q, 0, 2).removeO() == 1 + 2*q
assert sp.limit(x*sp.coth(x), x, 0) == 1

# hyperbolic space
g = k**2/sp.sinh(k*r)**2
assert sp.simplify(sp.diff(sp.sinh(k*r)**2/k**2*g, r)) == 0
assert sp.simplify(sp.diff(r**2*g, r)) != 0

# Exchange sign: interaction energy of two point sources at separation d.
# int grad(1/r1).grad(1/r2) d^3x, using the sphere mean of 1/r2 about source 1.
s_, mu = sp.symbols('s mu', positive=True)
# sphere mean (1/2) int dmu / sqrt(r^2+d^2-2 r d mu) = (r+d-|r-d|)/(2 r d)
prim_out = (-(r - d) + (r + d))/(2*r*d)
prim_in = (-(d - r) + (r + d))/(2*r*d)
assert sp.simplify(prim_in - 1/d) == 0 and sp.simplify(prim_out - 1/r) == 0
for rv, expected in ((sp.Rational(1, 3), prim_in), (sp.Integer(5), prim_out)):
    num = sp.integrate(1/sp.sqrt(rv**2 + 4 - 4*rv*mu), (mu, -1, 1))/2
    assert sp.simplify(num - expected.subs({r: rv, d: 2})) == 0
radial = lambda mean, lo, hi: sp.integrate(r**2*sp.diff(1/r, r)*sp.diff(mean, r), (r, lo, hi))
grad_int = 4*sp.pi*(radial(1/d, 0, d) + radial(1/r, d, sp.oo))
assert sp.simplify(grad_int - 4*sp.pi/d) == 0
# field of laplacian(phi)=q delta: flux 4 pi r^2 phi' = q fixes phi
q1, q2 = sp.symbols('q1 q2', positive=True)
C = sp.symbols('C')
C0 = sp.solve(4*sp.pi*r**2*sp.diff(C/r, r) - 1, C)[0]
cross_grad = q1*q2*C0**2*grad_int          # int grad phi1 . grad phi2
cross_source = q1*q2*C0/d                  # rho1 phi2 at source 1 (= rho2 phi1)
# spin 0: laplacian phi = rho, H = int (1/2|grad phi|^2 + rho phi)
U0 = sp.simplify(cross_grad + 2*cross_source)
# spin 1: laplacian A0 = -rho, H = -int (1/2|grad A0|^2 - rho A0); A0 = -phi
U1 = sp.simplify(-(cross_grad - 2*(-cross_source)))
assert sp.simplify(U0 + q1*q2/(4*sp.pi*d)) == 0 and sp.simplify(U1 - q1*q2/(4*sp.pi*d)) == 0
assert bool(-sp.diff(U0, d) < 0) and bool(-sp.diff(U1, d) > 0)

# derivative flux: J = g - l^2 grad(div g) is Newtonian while g is not (alpha = -1 and alpha > 0)
al = sp.symbols('alpha', real=True)
phi = -G*M*(1 + al*sp.exp(-r/l))/r
g = -sp.diff(phi, r)
divg = sp.diff(r**2*g, r)/r**2
J = g - l**2*sp.diff(divg, r)
assert sp.simplify(J + G*M/r**2) == 0
for val in (-1, 1, 3):
    assert sp.simplify(sp.diff(r**2*g, r).subs(al, val)) != 0
# algebraic power law j = s^n with flux qM and h = G f M: M drops out only for n = 1
h, q = sp.symbols('h q', positive=True)
for n, ok in ((1, True), (2, False), (3, False)):
    f_ = sp.symbols('f', positive=True)
    expr = 4*sp.pi*r**2*(G*f_*M)**n/(q*M)
    assert (sp.diff(expr, M) == 0) == ok
assert sp.solve(sp.Symbol('f', positive=True)*G*M*4*sp.pi*r**2 - q*M, sp.Symbol('f', positive=True)) == [q/(4*sp.pi*G*r**2)]
# without the additive source: j = s^2, Q = q M^2 gives h proportional to M/r
assert sp.simplify(sp.sqrt(q*M**2/(4*sp.pi*r**2)) - M*sp.sqrt(q)/(2*sp.sqrt(sp.pi)*r)) == 0
print('F04 ok')

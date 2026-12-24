"""R266 F04: exact checks for precession, relativity, curved space and time dependence."""
import sympy as sp

nu = sp.symbols("nu")
mu, p, kap, c, e, k, ell = sp.symbols("mu p kappa c e k ell", positive=True)

# r^-3: integral of r^2 df cos = kap/p int (1+e cos) cos
I = sp.integrate((1 + e * sp.cos(nu)) * sp.cos(nu), (nu, 0, 2 * sp.pi))
assert sp.simplify(kap / p * I / (mu * e) - sp.pi * kap / (mu * p)) == 0
# Schwarzschild term
I = sp.integrate((1 + e * sp.cos(nu)) ** 2 * sp.cos(nu), (nu, 0, 2 * sp.pi))
h2 = mu * p
assert sp.simplify(3 * mu * h2 / (c**2 * p**2) * I / (mu * e) - 6 * sp.pi * mu / (c**2 * p)) == 0
# power change: by parts, int ln(1+e cos) cos = e int sin^2/(1+e cos); compare Taylor series in e
N = 8
integrand = sp.series(sp.sin(nu) ** 2 * e / (1 + e * sp.cos(nu)), e, 0, N).removeO()
lhs = sum(sp.integrate(integrand.coeff(e, j), (nu, 0, 2 * sp.pi)) * e**j for j in range(N))
rhs = sp.series(2 * sp.pi * (1 - sp.sqrt(1 - e**2)) / e, e, 0, N).removeO()
assert sp.expand(lhs - rhs) == 0
assert sp.simplify((1 - sp.sqrt(1 - e**2)) / e**2 - 1 / (1 + sp.sqrt(1 - e**2))) == 0
# Hooke term: int cos/(1+e cos)^3 = -3 pi e (1-e^2)^(-5/2), series check
integrand = sp.series(sp.cos(nu) / (1 + e * sp.cos(nu)) ** 3, e, 0, N).removeO()
lhs = sum(sp.integrate(integrand.coeff(e, j), (nu, 0, 2 * sp.pi)) * e**j for j in range(N))
rhs = sp.series(-3 * sp.pi * e * (1 - e**2) ** sp.Rational(-5, 2), e, 0, N).removeO()
assert sp.expand(lhs - rhs) == 0
a = p / (1 - e**2)
adv = k * p**3 / (mu * e) * (-3 * sp.pi * e * (1 - e**2) ** sp.Rational(-5, 2))
assert sp.simplify(adv / (-3 * sp.pi * k * a**3 * sp.sqrt(1 - e**2) / mu) - 1) == 0

# special relativity: derivative of the energy relation
th, m, E = sp.symbols("theta m E")
u = sp.Function("u")(th)
rel = (E + m * mu * u) ** 2 - m**2 * c**4 - c**2 * m**2 * ell**2 * (u.diff(th) ** 2 + u**2)
ode = u.diff(th, 2) + (1 - mu**2 / (c**2 * ell**2)) * u - mu * E / (m * c**2 * ell**2)
assert sp.simplify(rel.diff(th) + 2 * c**2 * m**2 * ell**2 * u.diff(th) * ode) == 0

# curved surfaces
r = sp.symbols("r", positive=True)
for S, K in ((sp.sin(r), 1), (sp.sinh(r), -1), (r, 0)):
    U = S.diff(r) / S
    assert sp.simplify((U.diff(r) + 1 / S**2).rewrite(sp.exp)) == 0
    assert sp.simplify((1 / S**2 - U**2 - K).rewrite(sp.exp)) == 0
    cot = S.diff(r)
    Ueff = ell**2 / (2 * S**2) - mu * cot / S
    l2 = mu * S / cot
    assert sp.simplify((Ueff.diff(r).subs(ell, sp.sqrt(l2))).rewrite(sp.exp)) == 0
    T2 = 4 * sp.pi**2 * S**4 / l2
    assert sp.simplify(T2 - 4 * sp.pi**2 * S**3 * cot / mu) == 0
assert sp.simplify(sp.sin(1) ** 3 * sp.cos(1) - sp.sin(sp.Rational(1, 2)) ** 3 * sp.cos(sp.Rational(1, 2)) * 8) != 0
P, Q, R = sp.symbols("P Q R")
u = sp.sqrt(P + Q * sp.cos(2 * th) + R * sp.sin(2 * th))
assert sp.simplify((u**3 * (u.diff(th, 2) + u)) - (P**2 - Q**2 - R**2)) == 0

# Meshcherskii scaling x = lam X(t/lam)
t, al = sp.symbols("t alpha")
lam = 1 + al * t
X = sp.Function("X")
tau = t / lam
x = lam * X(tau)
assert sp.simplify(tau.diff(t) - lam**-2) == 0
xdd = x.diff(t, 2).doit()
d2 = sp.Derivative(X(tau), t).doit()
s = sp.symbols("s")
target = lam**-3 * X(s).diff(s, 2).subs(s, tau).doit()
assert sp.simplify((xdd - target).doit()) == 0
# Lissajous 1:2
assert sp.cos(t + 2 * sp.pi) == sp.cos(t) and sp.cos(2 * (t + 2 * sp.pi)) == sp.cos(2 * t)
print("PASS R266 F04")

"""E-019. Symbolic radial fit, geometry and optical split controls."""
import sympy as s

u, r, a, M, G, c, g, b = s.symbols('u r a M G c g b', positive=True)
F = u**2/(1-s.exp(-u))
eta = 1-u/(2*(s.exp(u)-1))
assert s.simplify(F.diff(u) - u*s.exp(u)*(2*(s.exp(u)-1)-u)/(s.exp(u)-1)**2) == 0
assert s.simplify(F.diff(u)*u/(2*F)-eta) == 0
assert s.limit(1/eta, u, 0, dir='+') == 2 and s.limit(1/eta, u, s.oo) == 1
assert s.series(F,u,0,6).removeO() == u+u**2/2+u**3/12-u**5/720
assert s.simplify(F.subs(u,s.log(2))-2*s.log(2)**2) == 0
# Same observed acceleration, different scales: u=ln2 and u=ln3.
for x, gb in [(2,s.Rational(1,2)), (3,s.Rational(2,3))]:
    assert s.simplify(g*gb/s.log(x)**2 * F.subs(u,s.log(x)) - g) == 0
mass = M/(1-s.exp(-a/r))
rho = M*a*s.exp(-a/r)/(4*s.pi*r**4*(1-s.exp(-a/r))**2)
assert s.simplify(mass.diff(r)-4*s.pi*r**2*rho) == 0
assert s.limit(r**2*rho, r, s.oo) == M/(4*s.pi*a)
assert s.limit(G*mass/r,r,s.oo) == G*M/a
assert (G*M/a)**2/(G*M/a**2) == G*M
assert g/(s.pi*G) == 2*(g/(2*s.pi*G))
f, U = [s.Function(name)(r) for name in ("f", "U")]
metric = (1-f)*U
assert s.simplify(-metric.diff(r).subs(U.diff(r),-g/c**2) - ((1-f)*g/c**2+f.diff(r)*U)) == 0
print("PASS F02 positive radial fit, inverse sensitivities, free scale, spherical density, geometry and optical sign")

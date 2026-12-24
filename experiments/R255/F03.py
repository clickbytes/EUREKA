"""R255 F03 exact checks: spherical model, spin wave, eight-vertex relations."""
import sympy as sp

D, T, J, p, k, mu = sp.symbols("D T J p k mu", positive=True)
R = sp.Rational

alpha, beta, gamma = (D - 4)/(D - 2), R(1, 2), 2/(D - 2)
delta, nu, eta = (D + 2)/(D - 2), 1/(D - 2), 0
for expr in (alpha + 2*beta + gamma - 2, gamma - beta*(delta - 1),
             gamma - nu*(2 - eta), 2 - alpha - D*nu):
    assert sp.simplify(expr) == 0
assert [e.subs(D, 3) for e in (alpha, gamma, delta, nu)] == [-1, 2, 5, 1]
assert gamma.subs(D, 3) != 1                                  # control: not mean field

# radial form of the crossover integral: x^(D-3)/(1+x^2) converges for 2<D<4
x = sp.Symbol("x", positive=True)
I = sp.integrate(x**0/(1 + x**2), (x, 0, sp.oo))              # D = 3
assert I == sp.pi/2

# equation of state h = m (t+m^2)^(2/(D-2)) at D = 3
m, s = sp.symbols("m s", positive=True)
h = m*(s + m**2)**2
assert sp.limit(h.subs(s, 0)/m**5, m, 0) == 1                 # delta = 5
assert sp.limit(sp.diff(h, m).subs(m, 0)/s**2, s, 0) == 1     # gamma = 2

# constraint is the stationarity of g
r, hh, W = sp.symbols("r h W", positive=True)
assert sp.expand((k*T*W/2 + hh**2/(2*r**2) - R(1, 2))*2 - (k*T*W + (hh/r)**2 - 1)) == 0

# spin wave
eta_p = p**2*k*T/(2*sp.pi*J)
assert sp.simplify(eta_p - R(1, 2)*p**2*k*T/(sp.pi*J)) == 0
assert sp.diff(eta_p, T) != 0

# eight-vertex relations
al, be, ga, n = 2 - sp.pi/mu, sp.pi/(16*mu), 7*sp.pi/(8*mu), sp.pi/(2*mu)
assert sp.simplify(al + 2*be + ga - 2) == 0
assert sp.simplify(2 - al - 2*n) == 0
assert be.subs(mu, sp.pi/2) == R(1, 8) and ga.subs(mu, sp.pi/2) == R(7, 4)
# below Tc: infinite susceptibility for D = 3, finite for D > 4
assert sp.diff(h.subs(s, -s), m).subs(m, sp.sqrt(s)).expand() == 0
assert sp.simplify(sp.diff(m*(m**2 - s), m).subs(m, sp.sqrt(s)) - 2*s) == 0
print("ok F03")

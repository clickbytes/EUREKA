"""R318: exact and high-precision checks. Replay: .venv/bin/python experiments/R318/check.py"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 30

def mom(z, g):
    w = lambda t: mp.e**(-z*(mp.cosh(t)-1))*mp.sinh(t)**2*mp.cosh(t)
    T = mp.acosh(1+80/z)
    pts = [0, T/4, T/2, T]
    return mp.quad(lambda t: g(mp.cosh(t))*w(t), pts)/mp.quad(w, pts)

r = lambda z: mp.besselk(1, z)/mp.besselk(2, z)
# F04: r(z)=<1/gamma>; r' = -Cov(1/gamma,gamma) = r(r+3/z)-1 > 0
for z in map(mp.mpf, ['0.05', '0.5', '2', '10', '80']):
    assert mp.almosteq(mom(z, lambda g: 1/g), r(z), 1e-18)
    assert mp.almosteq(mom(z, lambda g: g), r(z)+3/z, 1e-18)
    d = mp.diff(r, z)
    assert d > 0 and mp.almosteq(d, r(z)*(r(z)+3/z)-1, 1e-12)
assert abs(r(mp.mpf('1e-4'))/(mp.mpf('1e-4')/2)-1) < 1e-6
assert abs((1-r(mp.mpf(10**4)))*10**4-mp.mpf(3)/2) < 1e-3
# two species at one T: inversion of clock readings returns the mass ratio
zA, zB = mp.mpf(7), mp.mpf(21)
iA, iB = (mp.findroot(lambda z: r(z)-r(x), x*mp.mpf('1.1')) for x in (zA, zB))
assert mp.almosteq(iB/iA, 3, 1e-20)
# shape test: ln[P(gamma)/(gamma sqrt(gamma^2-1))] is linear in gamma with slope -z
g, z = sp.symbols('g z', positive=True)
P = g*sp.sqrt(g**2-1)*sp.exp(-z*g)
L = sp.expand_log(sp.log(P/(g*sp.sqrt(g**2-1))), force=True)
assert sp.simplify(sp.diff(L, g)+z) == 0
# the same mean tick ratio from a state that is not Juttner (all particles one speed)
rr = r(5)
assert 0 < rr < 1 and abs(mom(5, lambda x: x**-2)-rr**2) > 1e-3  # Juttner differs from the one-speed state in <1/gamma^2>

# F02: equilibrium of a free gas f=F(-beta.p). L_beta(m^2 g) for beta = b d/d(eta) in conformally flat space
e, b, m0 = sp.symbols('eta b m0', positive=True)
a = sp.Function('a')(e)
eta = sp.diag(-1, 1, 1, 1)
lie = lambda G: b*G.diff(e)          # beta has constant components
assert sp.simplify(lie(a**2*eta) - 2*b*a.diff(e)/a*a**2*eta) == sp.zeros(4)  # conformal Killing
assert lie(a**2*eta) != sp.zeros(4)                       # not Killing
assert sp.simplify(lie((m0/a)**2*a**2*eta)) == sp.zeros(4)  # Killing of m^2 g: equilibrium back
assert sp.simplify(lie(m0**2*a**2*eta)) != sp.zeros(4)      # NEGATIVE CONTROL: fixed mass, expanding
# beta^mu and z are unchanged by point-dependent units
x, O, N, b0, m = sp.symbols('x Omega N b0 m', positive=True)
zof = lambda mass, g00: mass*sp.sqrt(-g00*b0**2)
assert sp.simplify(zof(m/O, -O**2*N**2) - zof(m, -N**2)) == 0      # Tolman-Klein: z = b0 m N
# two species: one frame only if the mass ratio is constant along beta
rho = sp.Function('rho')(e)
assert sp.simplify(lie((rho*m0/a)**2*a**2*eta)[1, 1]) != 0

# F02: KMS and the clock
s = sp.symbols('s', positive=True)
H = sp.diag(0, 1, 1, 2)
rho_ = sp.diag(1, sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 6))/2   # two temperatures
A = sp.Matrix(4, 4, lambda i, j: i+2*j+1); B = sp.Matrix(4, 4, lambda i, j: 2*i-j+3)
assert (rho_*A*(rho_*B*rho_.inv())).trace() == (rho_*B*A).trace()   # KMS for its own modular flow
assert rho_[1, 1] != rho_[2, 2] and H[1, 1] == H[2, 2]              # no beta for H
beta, c = sp.symbols('beta c', positive=True)
assert sp.simplify((c*beta)*(H/c) - beta*H) == sp.zeros(4)
M = beta*H.applyfunc(lambda E: E**2)     # not proportional to H: a nonlinear change of generator
ratios = {sp.simplify(M[i, i]/(beta*H[i, i])) for i in range(1, 4)}
assert len(ratios) > 1
# boost: a thermal state at rest is not passive for the Hamiltonian of a moving frame
v = sp.Rational(1, 2)
modes = [(sp.Integer(1), sp.Integer(1)), (sp.Rational(4, 5), -sp.Rational(4, 5))]
Ep = [E - v*p for E, p in modes]
assert Ep[0] < Ep[1] and modes[0][0] > modes[1][0]  # lower E' has the lower weight exp(-E)
# independence: the step identity of the proof, and what breaks it
x1, x2, h, bb = sp.symbols('x1 x2 h beta', real=True)
g1 = lambda y: -bb*y + 2
g2 = lambda y: -bb*y + 5
assert sp.expand((g1(x1+h)-g1(x1)) - (g2(x2+h)-g2(x2))) == 0
power = lambda y: (1+y)**-2                  # NEGATIVE CONTROL: not a product of the sum
assert power(1+1)/power(0+2) == 1 and power(1)*power(1) != power(0)*power(2)
# equal ladders: equal joint weight at equal total forces one common ratio
w, u = sp.symbols('w0:3', positive=True), sp.symbols('u0:3', positive=True)
eqs = [w[i]*u[j] - w[k]*u[l] for i in range(3) for j in range(3) for k in range(3) for l in range(3)
       if i+j == k+l and (i, j) < (k, l)]
sol = sp.solve([e.subs({w[0]: 1, u[0]: 1}) for e in eqs], [w[2], u[1], u[2]], dict=True)
assert sol == [{w[2]: w[1]**2, u[1]: w[1], u[2]: w[1]**2}]
# all sums distinct (levels {0,1} and {0,sqrt2}): no condition on the weights
assert len({sp.Integer(i)+j for i in (0, 1) for j in (0, sp.sqrt(2))}) == 4
print("PASS R318")

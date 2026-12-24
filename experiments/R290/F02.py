"""R290/F02 exact checks: tail and start obstructions."""
import sympy as sp

t, T, y = sp.symbols("t T y", positive=True)
g = sp.symbols("g", positive=True)
# the log integral of an exponential tail diverges
I = sp.integrate(g * t / (1 + t**2), (t, 0, T))
assert sp.simplify(I - g * sp.log(1 + T**2) / 2) == 0
assert sp.limit(I, T, sp.oo) == sp.oo
# negative control: a stretched exponent 1/2 gives a finite integral
u = sp.symbols("u", positive=True)  # t = u**2
J = sp.integrate(2 * u**2 / (1 + u**4), (u, 0, sp.oo))
assert sp.simplify(J - sp.pi / sp.sqrt(2)) == 0
# constant in the linear start of the cut Lorentzian
assert sp.integrate((1 - sp.cos(y)) / y**2, (y, 0, sp.oo)) == sp.pi / 2
# weight below the floor
E, G, w0 = sp.symbols("E G w0", positive=True)
L = G / (2 * sp.pi) / ((E + w0)**2 + G**2 / 4)  # E -> -E
w = sp.atan(G / (2 * w0)) / sp.pi
F = sp.atan(2 * (E + w0) / G) / sp.pi
assert sp.simplify(sp.diff(F, E) - L) == 0
assert sp.simplify(sp.limit(F, E, sp.oo) - F.subs(E, 0)
                   - (sp.Rational(1, 2) - sp.atan(2 * w0 / G) / sp.pi)) == 0
for r in (sp.Rational(1, 10), 1, 7):
    assert abs(sp.N(w.subs({G: r, w0: 1}) - (sp.Rational(1, 2) - sp.atan(2 / sp.Integer(1) / r) / sp.pi), 40)) < 1e-35
    assert sp.N(w.subs({G: r, w0: 1}) - r / (2 * sp.pi)) < 0
assert sp.limit(E**2 * G / (2 * sp.pi) / ((E - w0)**2 + G**2 / 4), E, sp.oo) == G / (2 * sp.pi)
# mean energy diverges
assert sp.limit(sp.integrate(E / (E**2 + 1), (E, 0, T)), T, sp.oo) == sp.oo
# time-dependent H: p = exp(-G t), solves Schrodinger, rate of theta
th = sp.acos(sp.exp(-G * t / 2))
psi = sp.Matrix([sp.cos(th), sp.sin(th)])
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
res = sp.I * psi.diff(t) - sp.diff(th, t) * sy * psi
assert res.applyfunc(sp.simplify) == sp.zeros(2, 1)
assert sp.simplify(psi[0]**2 - sp.exp(-G * t)) == 0
rate = G / 2 * sp.exp(-G * t / 2) / sp.sqrt(1 - sp.exp(-G * t))
assert sp.simplify(sp.diff(th, t) - rate) == 0
assert sp.limit(rate.subs(G, 1), t, 0, "+") == sp.oo
# second time-dependent model: finite mean energy, bounded below, linear start
c = sp.symbols("c", positive=True)
th2 = sp.sqrt(G * t)
psi2 = sp.Matrix([sp.cos(th2), sp.sin(th2)])
perp = sp.Matrix([-sp.sin(th2), sp.cos(th2)])
H = sp.diff(th2, t) * sy + c / t * perp * perp.T
assert (sp.I * psi2.diff(t) - H * psi2).applyfunc(sp.simplify) == sp.zeros(2, 1)
assert sp.simplify(H[0, 0] - c / t * sp.sin(th2)**2) == 0
Lam, v = c / t, sp.diff(th2, t)
assert sp.simplify(v**2 / Lam - G / (4 * c)) == 0  # lowest eigenvalue >= -v^2/Lam
low = (Lam - sp.sqrt(Lam**2 + 4 * v**2)) / 2
assert sp.N((low + G / (4 * c)).subs({G: 3, c: 2, t: 5})) > 0
assert sp.series(psi2[0]**2, t, 0, 2).removeO() == 1 - G * t
# negative control: in the first model |H| = theta' diverges at 0
# two-state variance bound: 1-p = sin^2(g t) <= (g t)^2 ; no linear term
assert sp.series(sp.sin(g * t)**2, t, 0, 3).removeO() == g**2 * t**2
# non-Hermitian control has a linear start
assert sp.series(sp.exp(-G * t), t, 0, 2).removeO() == 1 - G * t
print("PASS F02")

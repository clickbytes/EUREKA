"""R290/F03 exact checks: solvable models and bounds."""
import sympy as sp

t, tau = sp.symbols("t tau", nonnegative=True)
k, s = sp.symbols("k s", positive=True)
g2 = k**2 * (1 - s**2) / 4
a = (1 + s) / (2 * s) * sp.exp(-k * (1 - s) * t / 2) - (1 - s) / (2 * s) * sp.exp(-k * (1 + s) * t / 2)
assert sp.simplify(a.diff(t, 2) + k * a.diff(t) + g2 * a) == 0
assert sp.simplify(a.subs(t, 0) - 1) == 0 and sp.simplify(a.diff(t).subs(t, 0)) == 0
# error bound: ratio decreases on [1/2,1] and is below 10/3 at s=1/2
eps = (1 - s**2) / 4
ratio = ((1 - s) / (2 * s) + (1 - s) / ((1 + s) * sp.E)) / eps
closed = 2 / (s * (1 + s)) + 4 / ((1 + s)**2 * sp.E)
assert sp.simplify(ratio - closed) == 0
num, den = sp.fraction(sp.together(sp.diff(closed, s)))
for v in (sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)):
    assert sp.N(sp.diff(closed, s).subs(s, v)) < 0
at = closed.subs(s, sp.Rational(1, 2))
assert sp.simplify(at - (sp.Rational(8, 3) + 16 / (9 * sp.E))) == 0
assert sp.N(at - sp.Rational(10, 3), 40) < 0
assert sp.N(at - 3, 40) > 0  # negative control: the constant 3 would fail
assert eps.subs(s, sp.Rational(1, 2)) == sp.Rational(3, 16)
# band E^2 exp(-E)
E = sp.symbols("E", positive=True)
assert sp.integrate(E**2 * sp.exp(-E), (E, 0, sp.oo)) == 2
assert sp.integrate(E * sp.exp(-E), (E, 0, sp.oo)) == 1
for v in (0, sp.Rational(1, 3), 2):
    q = 1 + sp.I * v
    val = sp.integrate(E**2 * sp.exp(-q * E), (E, 0, sp.oo), conds="none")
    assert sp.simplify(val - 2 / q**3) == 0
u = sp.symbols("u", positive=True)
assert sp.integrate(2 / (1 + u**2)**sp.Rational(3, 2), (u, 0, sp.oo)) == 2
assert sp.integrate(2 * u / (1 + u**2)**sp.Rational(3, 2), (u, 0, sp.oo)) == 2
# window of the probability bound, J = E^2 exp(-E), g = 1/100, w0 = 1
g2n = sp.Rational(1, 10**4)
Gam = 2 * sp.pi * g2n * sp.exp(-1)
def bound_p(x):
    d = 2 * g2n * (1 + 2 * g2n * x / Gam)
    return d * (2 * sp.exp(-sp.Rational(x, 2)) + d)
assert sp.N(bound_p(1) - sp.Rational(5, 10**4), 30) < 0
assert sp.N(bound_p(30) - sp.exp(-30), 30) > 0  # negative control: empty late on
# cut-Lorentzian bound algebra
w = sp.symbols("w", positive=True)
N = 1 / (1 - w)
assert sp.simplify((N - 1) + N * w - 2 * w / (1 - w)) == 0
# dark state: two equal levels, coupling vector (1,1)
c = sp.Matrix([1, 1])
dark = sp.Matrix([1, -1]) / sp.sqrt(2)
assert (c.T * dark)[0] == 0
e1 = sp.Matrix([1, 0])
assert sp.simplify((e1.T * dark)[0]**2) == sp.Rational(1, 2)  # p -> (1/2)^2
# sharp mode: a = cos(g t) solves the memory equation with K = 1
g, x = sp.symbols("g x", positive=True)
assert sp.simplify(sp.diff(sp.cos(g * t), t) + g**2 * sp.integrate(sp.cos(g * x), (x, 0, t))) == 0
print("PASS F03")

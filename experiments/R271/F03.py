"""F03: lowest radiating moments and the sources that remove them."""
import sympy as sp

# angular means on the sphere
th, ph = sp.symbols("theta phi")
n = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
def mean(f):
    return sp.simplify(sp.integrate(sp.integrate(sp.expand(f)*sp.sin(th), (ph, 0, 2*sp.pi)), (th, 0, sp.pi))/(4*sp.pi))
a, b, c, d, e = sp.symbols("a b c d e")
M = sp.Matrix([[a, c, d], [c, b, e], [d, e, -a - b]])
v = M*n
val = mean(v.dot(v) - (n.dot(v))**2)
assert sp.expand(val - (M*M).trace()/5) == 0
# electric quadrupole power: mu0/(16 pi^2 c) * 1/(4 c^2) * 4 pi/5 = mu0/(80 pi c^3)
assert sp.Rational(1, 16)*sp.Rational(1, 4)*sp.Rational(4, 5) == sp.Rational(1, 80)
assert sp.Rational(9, 720) == sp.Rational(1, 80)          # Q = 3 q convention
# scalar charge: rest-frame mean of (n.a)^2 is a^2/3, half the vector value 2/3
z = sp.Matrix([0, 0, 1])
assert mean((n.dot(z))**2) == sp.Rational(1, 3)
assert mean(1 - (n.dot(z))**2) == sp.Rational(2, 3)
# scalar charge g = q adds half: total loss and reaction work are 3/2 of the light value
assert 1 + mean((n.dot(z))**2)/mean(1 - (n.dot(z))**2) == sp.Rational(3, 2)
# radial current: transverse part vanishes (no spherical light)
assert (n.cross(n)) == sp.zeros(3, 1)

# two bodies, equal q/m, no external force
t = sp.symbols("t")
m1, m2, kap = sp.symbols("m1 m2 kappa", positive=True)
x1 = sp.Function("x1")(t)
x2 = sp.Function("x2")(t)
f = sp.Function("f")(t)
law = {sp.diff(x1, t, 2): f/m1, sp.diff(x2, t, 2): -f/m2}
dip = kap*m1*x1 + kap*m2*x2
assert sp.simplify(sp.diff(dip, t, 2).subs(law)) == 0
q1, q2 = sp.symbols("q1 q2")
gen = sp.simplify(sp.diff(q1*x1 + q2*x2, t, 2).subs(law))
assert sp.simplify(gen - f*(q1/m1 - q2/m2)) == 0
assert gen.subs({q1: 1, q2: 2, m1: 1, m2: 1}) != 0       # negative control
# each body accelerates, so the sum of single-charge rates is not zero
assert (f/m1)**2 + (f/m2)**2 != 0
print("PASS F03")

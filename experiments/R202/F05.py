"""E-065. Exact root shape, ratio range, orientation and calibration controls."""
import sympy as sp

R = sp.Rational
k, x, u, v, a, b, d, z, lam = sp.symbols("k x u v a b d z lam", positive=True)


def D(scale, position):
    return 1/sp.sqrt(1+(scale*position)**2)


def ratio(values):
    first, middle, last = values
    return (first-middle)/(first-last)


def equal(lhs, rhs):
    assert sp.simplify(lhs-rhs) == 0


weight = (1+x*u)**(-R(3, 2))
equal(sp.diff((1+x*u)**(-R(1, 2)), u), -x*weight/2)
score = sp.diff(weight, x)/weight
equal(score-score.subs(u, v), 3*(v-u)/(2*(1+x*u)*(1+x*v)))
equal(D(k, lam*z), D(k*lam, z))
equal(D(k, z)**2+(k*z*D(k, z))**2, 1)
for first, upper in [(0, 1), (a, (1/a-1/b)/(1/a-1/d))]:
    Q = ratio([D(k, p) for p in (first, b, d)])
    equal(sp.limit(Q, k, 0, dir="+"), (b**2-first**2)/(d**2-first**2))
    equal(sp.limit(Q, k, sp.oo), upper)

for first, expected in [(R(3, 4), R(13, 27)), (0, R(13, 20))]:
    settings = first, R(4, 3), R(12, 5)
    factors = [D(1, p) for p in settings]
    assert factors == [R(4, 5) if first else 1, R(3, 5), R(5, 13)]
    readings = [2+5*f for f in factors]
    assert readings[0] > readings[1] > readings[2]
    equal(ratio(readings), expected)
    reversed_gain = [2-5*f for f in factors]
    equal(ratio(reversed_gain), expected)
    assert reversed_gain[0] < reversed_gain[1] < reversed_gain[2]
    assert readings == [2+5*D(R(1, 2), 2*p) for p in settings]
    for trial in (R(1, 2), 1, 2):
        f, g, h = [D(trial, p) for p in settings]
        gain = (readings[0]-readings[2])/(f-h)
        offset = readings[0]-gain*f
        assert gain > 0
        equal(offset+gain*h, readings[2])
        assert (sp.simplify(offset+gain*g-readings[1]) == 0) == (trial == 1)
print("R202/F05 strict shape, rest and moving limits, two-point ambiguity and aliases PASS")

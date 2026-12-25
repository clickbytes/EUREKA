"""Exact controls for bounded-speed opposed beam reconstruction."""
import sympy as sp

h, E, B, A, eps, d = sp.symbols("h E B A eps d", positive=True)
x = sp.symbols("x", real=True)
q = (1-h)/(1+h)
K = 4*h/(1-h**2)
assert sp.simplify(1/q-q-K) == 0
assert sp.simplify(((E-B)*(1-x)**2+B*(1+x)**2)-E*(1-x)**2-4*B*x) == 0
assert sp.simplify(sp.diff(K, h)-4*(1+h**2)/(1-h**2)**2) == 0
assert sp.simplify(sp.diff((1-h)**2/(4*h), h)-(1-1/h**2)/4) == 0
minimum = eps/(sp.sqrt(d**2+eps**2)+d)
assert sp.simplify(2*eps/K.subs(h, minimum)-d) == 0
forward = q*A+B/q
backward = A/q+q*B
denominator = 1/q**2-q**2
assert sp.simplify((forward/q-q*backward)/denominator-B) == 0
assert sp.simplify((backward/q-q*forward)/denominator-A) == 0
assert sp.simplify((q+1/q)/denominator-1/K) == 0
assert sp.simplify(sp.diff(sp.log((E-B)/B)/4, B)+E/(4*B*(E-B))) == 0
speed = sp.Rational(3, 5)
assert q.subs(h, speed) == sp.Rational(1, 4)
slope = K.subs(h, speed)
assert slope == sp.Rational(15, 4)
for first, second in [(16, 0), (12, sp.Rational(1, 4)), (8, sp.Rational(1, 2))]:
    assert forward.subs({h: speed, A: first, B: second}) == 4
tolerance = sp.Rational(15, 128)
lower = sp.Rational(1, 16)
width = 2*tolerance/slope
upper = lower+width
assert upper == sp.Rational(1, 8)
report = sp.Rational(17, 4)+slope*(lower+upper)/2
assert report == sp.Rational(589, 128)
assert (17-lower)*upper/(lower*(17-upper)) == sp.Rational(271, 135)
assert tolerance == abs(report-sp.Rational(17, 4)-slope*upper)
assert tolerance == abs(report-sp.Rational(17, 4)-slope*lower)
assert lower/(4*slope) == sp.Rational(1, 240)
assert 4*lower/slope == sp.Rational(1, 15)
print("R399 signed probe slope, optimum, missing total, paired inverse and rapidity witness PASS")

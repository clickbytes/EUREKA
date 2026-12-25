"""R379 analytic controls. Coordinates t and x in metres, velocities divided by c."""
from sympy import Matrix, Rational, diag, diff, exp, simplify, sqrt, symbols, tanh

r, h, v, t, slope, w = symbols("r h v t slope w", real=True)
a = 1 / sqrt(3)
rest = Matrix([1, 0, 0, 0])
assert diag(-1, 1, 1, 1) - 2*rest*rest.T == diag(-3, 1, 1, 1)

# First row = integrability, second row = current equation in the D,E basis.
Dr, Er, Dh, Eh = symbols("Dr Er Dh Eh")
for sign in (-1, 1):
    combination = (Dr + Eh) + sign*a*(3*Dh + Er)
    transported = Dr + sign*sqrt(3)*Dh + sign*a*(Er + sign*sqrt(3)*Eh)
    assert simplify(combination - transported) == 0
    speed = (v + sign*a)/(1 + sign*a*v)
    assert simplify(1-speed**2 - (1-v**2)*(1-a**2)/(1+sign*a*v)**2) == 0

speed = (v+a)/(1+a*v)
assert simplify(diff(speed, v)*(1-v**2) - (1-speed**2)) == 0
jacobian = 1+t*(1-speed**2)*slope
rx = slope/jacobian
rt = -speed*rx
# Divide both D and E by cosh r, where v=tanh r.
along = rt + v*rx
across = v*rt + rx
assert simplify(along + a*across) == 0
assert simplify(3*a*along + across) == 0

assert simplify(diff(2*w**2*exp(1-w), w) - 2*w*(2-w)*exp(1-w)) == 0
assert exp(1) > Rational(8, 3)
delta = Rational(1, 100)
lower = Rational(4, 5)
upper = 1/lower
# exp(-1/5)>1-1/5, and the reciprocal bound follows.
assert delta/lower == Rational(1, 80)
assert delta/upper == Rational(1, 125)
assert 9*delta < 1-Rational(1, 10)
rate = 3*delta/lower
minimum = 1-6*rate
assert minimum == Rational(31, 40)
assert 1+6*rate/minimum == Rational(40, 31)
assert 3/a < 6
assert tanh(0)**2 == 0
assert tanh(Rational(1, 125))**2 > 0
print("PASS R379 principal rest form, characteristics, simple wave, smooth bounds and stability")

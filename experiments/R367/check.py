"""Exact planar checks in metres and seconds. Positive square-root branch."""
from sympy import Matrix, Rational, cos, diag, diff, eye, simplify, sin, sqrt, symbols, zeros

d, h, area = symbols("d h area", positive=True)
C = Matrix([[d, h/d], [0, area/d]])
G = Matrix([[d**2, h], [h, (h**2+area**2)/d**2]])
assert simplify(C.T*C-G) == zeros(2)
assert simplify(G.det()-area**2) == 0
assert 1 - Rational(7, 2)**2 == -Rational(45, 4)

t, omega = symbols("t omega", real=True)
J = Matrix([[0, -1], [1, 0]])
angle = omega*t
rotation = Matrix([[cos(angle), -sin(angle)], [sin(angle), cos(angle)]])
base = diag(3, 4)
moving = rotation*base
assert simplify(moving.T*moving - base.T*base) == zeros(2)
assert simplify(diff(moving, t) - omega*J*moving) == zeros(2)
assert diff(moving, t).subs({t: 0, omega: 1}) == Matrix([[0, -4], [3, 0]])
assert simplify(diff(moving.T*moving, t)) == zeros(2)
assert diff(moving, t).subs(omega, 0) == zeros(2)

dilating = (1+t)*moving
rate = simplify(diff(dilating, t)*dilating.inv())
assert simplify((rate+rate.T)/2-eye(2)/(1+t)) == zeros(2)
for sign in [1, -1]:
    oriented = rotation*diag(1, sign)*C
    assert simplify(oriented.T*oriented-G) == zeros(2)
    assert simplify(oriented.det()-sign*area) == 0

# At a collinear instant, a changing height leaves all squared ranges
# stationary to first order while the area changes.
line = Matrix([[1, 2], [0, t]])
assert diff(line.T*line, t).subs(t, 0) == zeros(2)
assert diff(line.det(), t).subs(t, 0) == 1
print("PASS R367 F01-F05: Gram, invalid triangle, hidden spin, dilation, parity, rank loss")

"""R259/F05: alternative routes to equal cross coefficients."""
from sympy import Matrix, symbols, zeros, eye, cos, sin, simplify, diag

# Isotropy and mirrors: each tensor is scalar, two cross scalars stay free.
a, b, th = symbols('a b theta')
rot = Matrix([[cos(th), -sin(th)], [sin(th), cos(th)]])
for R_ in (rot, diag(1, -1)):
    for c in (a, b):
        assert simplify(R_ * (c * eye(2)) * R_.T - c * eye(2)) == zeros(2)
big = Matrix([[2, 0, a, 0], [0, 2, 0, a], [b, 0, 2, 0], [0, b, 0, 2]])
assert big.subs({a: 1, b: 0}) != big.subs({a: 1, b: 0}).T
assert all(v > 0 for v in ((big + big.T) / 2).subs({a: 1, b: 0}).eigenvals())

# Tight coupling J2 = c J1 plus X.L.X >= 0 forces b = c a.
x, y, A, B, c = symbols('x y A B c')
sigma = Matrix([x, y]).T * Matrix([[A, B], [c * A, c * B]]) * Matrix([x, y])
assert (sigma[0] - (x + c * y) * (A * x + B * y)).expand() == 0
# Discriminant of the form in x is (c A - B)^2 y^2 >= 0: nonnegative only if B = c A.
poly = (x + c * y) * (A * x + B * y)
p = poly.expand()
disc = p.coeff(x, 1)**2 - 4 * p.coeff(x, 2) * p.subs(x, 0)
assert (disc - (B - c * A)**2 * y**2).expand() == 0
# Control: without tight coupling a positive form can be asymmetric.
L = Matrix([[2, 1], [0, 2]])
assert L != L.T and all(v > 0 for v in ((L + L.T) / 2).eigenvals())
print("ok F05")

"""Exact controls in signature -+++. Rest-space projections use the first metric."""
from sympy import Matrix, Rational as R, cosh, diag, diff, simplify, sinh, symbols, zeros

metric = diag(-1, 1, 1, 1)
C, S = symbols("C S", positive=True)
p, q, y, z = symbols("p q y z", real=True)
omega, L, tolerance = symbols("Omega L epsilon", positive=True)
U = Matrix([C, S, 0, 0])
V = Matrix([C, -S, 0, 0])
EU = Matrix([S, C, 0, 0])
EV = Matrix([-S, C, 0, 0])
w = Matrix([p, q, y, z])


def inner(left, right):
    return (left.T*metric*right)[0]


def reduce_unit(expr):
    return simplify(expr.expand().subs(C**2, 1+S**2))


def project(u, grad):
    return grad + inner(u, grad)*u


K = Matrix([1, 1, 0, 0])
assert inner(K, K) == 0
assert inner(K, w)*K+inner(w, K)*K-inner(K, K)*w == 2*inner(K, w)*K
for probe, axis, sign in [(U, EU, -1), (V, EV, 1)]:
    assert reduce_unit(inner(probe, probe)) == -1
    assert inner(probe, axis) == 0
    assert reduce_unit(inner(axis, axis)) == 1
    assert reduce_unit(inner(axis, project(probe, w)) - sign*S*p-C*q) == 0
    assert reduce_unit(inner(probe, project(probe, w))) == 0
    assert project(probe, w)[2:4, 0] == Matrix([y, z])
    assert simplify(project(probe, -w/omega**2) + project(probe, w)/omega**2) == zeros(4, 1)

# Twist in flat signature from the varying rapidity congruence.
k = symbols("k", real=True)
form = Matrix([-cosh(k*y), sinh(k*y), 0, 0])
assert simplify(form[1]*diff(form[0], y)-form[0]*diff(form[1], y)) == k
assert simplify(inner(form, form)) == -1
rest = Matrix([1, 0, 0, 0])
assert project(rest, rest/L) == zeros(4, 1)
forced = project(rest, Matrix([0, 1/L, 0, 0]))/omega**2
assert simplify(omega**2*inner(forced, forced)) == 1/(omega*L)**2

operator = Matrix([[-S,C,0,0],[0,0,1,0],[0,0,0,1],
                   [S,C,0,0],[0,0,1,0],[0,0,0,1]])
assert operator.T*operator == 2*diag(S**2, C**2, 1, 1)
assert operator.subs({S: 0, C: 1}).rank() == 3
assert operator.subs({S: R(3, 4), C: R(5, 4)}).rank() == 4
assert operator*Matrix([tolerance/S,0,0,0]) == Matrix([-tolerance,0,0,tolerance,0,0])
assert operator*Matrix([0,0,tolerance,0]) == Matrix([0,tolerance,0,0,tolerance,0])
assert R(5, 4)/R(3, 4) == R(5, 3)
assert 2*R(3, 5)/(1+R(3, 5)**2) == R(15, 17)
assert R(3, 10**20)/R(3, 4) == R(4, 10**20)
assert R(269, 100000) < R(3, 10**20)*299792458**2 < R(270, 100000)
assert diff((y/L)**2, y).subs(y, 0) == 0
assert ((y/L)**2).subs(y, L) == 1
print("PASS R391 F01-F05: null control, twisting congruence, bisector, sharp bounds, force compensation")

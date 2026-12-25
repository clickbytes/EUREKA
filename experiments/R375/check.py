"""Exact controls for common-ray inversion and a noninjective law."""
import sympy as sp

metric = sp.diag(-1, 1, 1, 1)
time = sp.eye(4)[:, 0]
x_axis, y_axis, z_axis = [sp.eye(4)[:, i] for i in (1, 2, 3)]


def inner(first, second):
    return (first.T*metric*second)[0]


def response(argument):
    return 1 + (1 - 1/argument**2)/2


beta = sp.symbols("beta", positive=True)
bulk = 1/sp.sqrt(1-beta**2)
forward = bulk*(time + beta*x_axis)
backward = bulk*(time - beta*x_axis)
assert sp.simplify(inner(forward, forward) + 1) == 0
assert sp.simplify(inner(forward + time, forward - time)) == 0
assert sp.simplify(inner(forward - time, forward - time) - 2*(bulk-1)) == 0
assert sp.simplify(forward+backward-2*time-2*(bulk-1)*time) == sp.zeros(4, 1)
assert forward.subs(beta, 0) == backward.subs(beta, 0) == time
n0, nx, ny, nz = sp.symbols("n0 nx ny nz", real=True)
ray = sp.Matrix([n0, nx, ny, nz])
assert sp.simplify(-inner(forward+backward, ray)/2 - bulk*n0) == 0
L = sp.symbols("L", positive=True)
assert sp.simplify(response(bulk*L) - response(L) - beta**2/(2*L**2)) == 0
assert sp.limit(beta**2/(2*L**2), L, sp.oo) == 0
speed = sp.Rational(3, 5)
arms = [(bulk*(time + speed*direction)).subs(beta, speed)
        for direction in (x_axis, -x_axis, y_axis, z_axis)]
assert {-inner(arm, time) for arm in arms} == {sp.Rational(5, 4)}
assert response(-inner(arms[0], time)) == sp.Rational(59, 50)
assert (1+speed)/(1-speed) == 4
x = sp.symbols("x", real=True)
polynomial = (x-1)**2*(x-sp.Rational(5, 4))**2
offset = polynomial/(1+polynomial)
for root in (1, sp.Rational(5, 4)):
    assert offset.subs(x, root) == sp.diff(offset, x).subs(x, root) == 0
assert offset.subs(x, 2) == sp.Rational(9, 25)
print("R375 bisectors, opposed velocities, precision bound, interpolation and echo PASS")

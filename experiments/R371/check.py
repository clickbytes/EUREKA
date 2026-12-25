"""Exact controls for radiation eigenframes. Components use a unit tetrad."""
import sympy as sp

metric = sp.diag(-1, 1, 1, 1)
time = sp.eye(4)[:, 0]
axes = [sp.eye(4)[:, i] for i in (1, 2, 3)]


def beam(direction):
    ray = time + direction
    assert (ray.T*metric*ray)[0] == 0
    return ray*ray.T


def flux(stress, observer):
    covector = metric*observer
    energy = (covector.T*stress*covector)[0]
    return (energy, -stress*covector - energy*observer)


right = beam(axes[0])
left = beam(-axes[0])
A, B = sp.symbols("A B", positive=True)
factor = (A/B)**sp.Rational(1, 4)
observer = (factor + 1/factor)*time/2 + (factor - 1/factor)*axes[0]/2
assert sp.simplify((observer.T*metric*observer)[0] + 1) == 0
energy, current = flux(A*right+B*left, observer)
assert sp.simplify(energy - 2*sp.sqrt(A*B)) == 0
assert sp.simplify(current) == sp.zeros(4, 1)
example = observer.subs({A: 4, B: 1})
assert sp.simplify(example[1]/example[0]) == sp.Rational(1, 3)
assert flux(right, time)[1] == axes[0]
assert (right*metric)**2 == sp.zeros(4)
assert flux(sp.zeros(4), observer) == (0, sp.zeros(4, 1))
pairs = [beam(axis)+beam(-axis) for axis in axes]
assert sum(pairs, sp.zeros(4)) == sp.diag(6, 2, 2, 2)
anisotropic = pairs[0]+2*pairs[1]+3*pairs[2]
assert anisotropic*metric == sp.diag(-12, 2, 4, 6)
assert (anisotropic*metric).trace() == 0
# A pair at right angles has a timelike sum of equally normalized rays.
skew = right + beam(axes[1])
rest = (2*time + axes[0] + axes[1])/sp.sqrt(2)
assert (rest.T*metric*rest)[0] == -1
assert flux(skew, rest) == (1, sp.zeros(4, 1))
print("R371 timelike frame, opposed and right-angle beams, null failure, spatial ties PASS")

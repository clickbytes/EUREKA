"""Exact finite probability challenges to the history implication."""
import sympy as sp

p = sp.Rational(3, 4)
base = sp.Matrix([p, 1-p])
moved = sp.Matrix([1-p, p])
assert all(value > 0 for value in [*base, *moved])
assert sum(base) == sum(moved) == 1
assert base[0]-moved[0] == sp.Rational(1, 2)
metric = sp.diag(-1, 1)
boost = sp.Matrix([[5, 3], [3, 5]])/4
time = sp.Matrix([1, 0])
assert boost.T*metric*boost == metric
assert -(time.T*metric*time)[0] < sp.Rational(11, 10)
assert -(time.T*metric*boost*time)[0] > sp.Rational(11, 10)
pair = [boost*time, boost.inv()*time]
assert -(pair[0].T*metric*pair[1])[0] == -((boost*pair[0]).T*metric*(boost*pair[1]))[0]
a, weight = sp.symbols("a weight", positive=True)
weights = sp.Matrix([1, weight])
assert sp.simplify((a*weights)/sum(a*weights) - weights/sum(weights)) == sp.zeros(2, 1)
r = sp.symbols("r", real=True)
detector = sp.Matrix([[1-r, r], [r, 1-r]])
assert sp.expand(detector.det()) == 1-2*r
assert (detector*(base-moved))[0].expand() == (1-2*r)/2
assert detector.subs(r, sp.Rational(1, 2))*base == detector.subs(r, sp.Rational(1, 2))*moved
assert detector.subs(r, 1)*base == moved
mixture = sp.Matrix([[2, 0, 1], [0, 2, 1]])/2
assert mixture*sp.Matrix([1, 1, -2]) == sp.zeros(2, 1)
assert (base+moved)/2 == sp.Matrix([1, 1])/2
reflection = sp.Matrix([[0, 1], [1, 0]])
assert reflection*base != base and reflection*sp.eye(2) == sp.eye(2)*reflection
x = sp.symbols("x", real=True)
assert sp.expand(x*(1-x) + (x-sp.Rational(1, 2))**2) == sp.Rational(1, 4)
assert 1/(2*160*sp.Rational(1, 4)**2) == sp.Rational(1, 20)
print("R403 shared supports, shifted weights, calibrated channels and finite controls PASS")

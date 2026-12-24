"""Independent raw release reconstruction and common gradient controls."""
import sympy as sp

x, y = sp.symbols("x y", real=True)
c = sp.symbols("c", positive=True)
origin = {x: 0, y: 0}
lam = 2 * sp.exp(x - y)
z = sp.Rational(3, 2) * sp.exp(2*x + y)
v = lam * z
electric = sp.Matrix([6 + x, -2 + y])
rows = [(1, 0), (0, 1), (1, 2)]
charges = [2, -3, 5]
masses = [a*lam + b*v for a, b in rows]
grad = lambda f: sp.Matrix([sp.diff(f, x), sp.diff(f, y)])
sig = []
odds = []
for m, charge in zip(masses, charges):
    minus = -c**2*grad(sp.log(m)) - charge*electric/m
    plus = -c**2*grad(sp.log(m)) + charge*electric/m
    sig.append(((plus + minus)/2).applyfunc(sp.simplify))
    odds.append(((plus - minus)/2).applyfunc(sp.simplify))
for i in range(1, len(masses)):
    raw_gradient = grad(sp.log(odds[0].dot(odds[0])) - sp.log(odds[i].dot(odds[i]))) / 2
    difference = (sig[i] - sig[0]).subs(origin).applyfunc(sp.simplify)
    assert (difference + c**2*raw_gradient.subs(origin)).applyfunc(sp.simplify) == sp.zeros(2, 1)
    reference = odds[0].subs(origin)/charges[0]
    target = odds[i].subs(origin)/charges[i]
    ratio = sp.simplify(reference.dot(reference)/target.dot(reference))
    assert ratio == sp.simplify((masses[i]/masses[0]).subs(origin))
f = [sp.simplify((b*v/m).subs(origin)) for (_, b), m in zip(rows, masses)]
mean0, mean1, mean2 = (s.subs(origin).applyfunc(sp.simplify)/(-c**2) for s in sig)
gradient = (mean1-mean0)/(f[1]-f[0])
common = mean0-f[0]*gradient
assert gradient == sp.Matrix([2, 1])
assert common == sp.Matrix([1, -1])
assert mean2 == common + f[2]*gradient
assert mean2 + sp.Matrix([1,0]) != common + f[2]*gradient
print("PASS independent raw release, odd mass ratio and gradient, common even-channel closure")

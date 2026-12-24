"""R266 F03: exact checks for the extra conserved vector."""
import sympy as sp

t = sp.symbols("t", real=True)
mu, q, k = sp.symbols("mu q k", positive=True)
X = sp.Matrix([sp.Function(n)(t) for n in "xyz"])
V = X.diff(t)
r = sp.sqrt(X.dot(X))
h = X.cross(V)
F = sp.Function("F")(r)


def on(vec, acc):
    return vec.subs({V[i].diff(t): acc[i] for i in range(3)})


def zero(vec):
    return all(sp.simplify(e) == 0 for e in vec)


acc = -F * X / r
A = V.cross(h) - mu * X / r
assert zero(on(A.diff(t), acc) - (r**2 * F - mu) * (X / r).diff(t))
kep = -mu * X / r**3
assert zero(on(A.diff(t), kep))
assert not zero(on(A.diff(t), -k * X))  # negative control: Hooke
assert zero(on((V * V.T + k * X * X.T).diff(t), -k * X))
assert sp.simplify(A.dot(X) - (h.dot(h) - mu * r)) == 0
E = V.dot(V) / 2 - mu / r
assert sp.simplify(sp.expand(A.dot(A) - mu**2 - 2 * E * h.dot(h))) == 0

# MICZ-Kepler
acc = -mu * X / r**3 + q**2 * X / r**4 + q * V.cross(X) / r**3
J = h - q * X / r
B = V.cross(J) - mu * X / r
assert zero(on(J.diff(t), acc))
assert zero(on(B.diff(t), acc))
assert sp.simplify(X.dot(J) + q * r) == 0
assert sp.simplify(sp.expand(B.dot(X) - (J.dot(J) - q**2 - mu * r))) == 0
print("PASS R266 F03")

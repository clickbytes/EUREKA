"""R221/F02: K<0 rotation failure and the K=0 control."""
import sympy as sp

k = sp.symbols("k", positive=True)
u, v, x, t = sp.symbols("u v x t", real=True)


def B(v_, K):
    return sp.Matrix([[1, -v_], [-K * v_, 1]]) / sp.sqrt(1 - K * v_**2)


# K = -k^2, theta = pi/3 twice: product is minus a member of the family.
s = sp.sqrt(3) / k
w = sp.simplify((s + s) / (1 - k**2 * s * s))
assert w == -s
assert sp.simplify(B(s, -k**2) * B(s, -k**2) + B(w, -k**2)) == sp.zeros(2)
assert sp.simplify(B(s, -k**2) * B(s, -k**2) - B(w, -k**2)) != sp.zeros(2)  # negative control
# Three such boosts give the half turn: time and space both reverse.
assert sp.simplify(B(s, -k**2) ** 3) == -sp.eye(2)
# It is a rotation: orthogonal in (x, t/k).
D = sp.diag(1, 1 / k)
R = sp.simplify(D * B(s, -k**2) * D.inv())
assert sp.simplify(R.T * R - sp.eye(2)) == sp.zeros(2) and sp.simplify(R.det()) == 1

# K = 0 satisfies every premise.
G = lambda a: B(a, 0)
assert G(u) * G(v) == G(u + v)
assert sp.simplify(G(v).inv() - G(-v)) == sp.zeros(2)
P = sp.diag(-1, 1)
assert P * G(v) * P == G(-v)
assert (G(v) * sp.Matrix([x, t]))[1] == t
assert G(v).det() == 1
# No finite speed is invariant under K = 0.
V = sp.symbols("V", positive=True)
assert sp.solve((V + v) - V, v) == [0]
print("ok F02")

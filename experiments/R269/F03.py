"""R269 F03: massive fields and the massless limit. Exact symbolic checks."""
import sympy as sp
from common import *

m, K, J0, J1, J2 = sp.symbols("m K J0 J1 J2", positive=True)
w = sp.sqrt(K**2 + m**2)

# Longitudinal polarization of a massive vector with momentum K along z (contravariant).
eL = sp.Matrix([K, 0, 0, w]) / m
kv = sp.Matrix([w, 0, 0, K])
dot = lambda x, y: sp.simplify((x.T * eta * y)[0])
assert dot(eL, eL) == 1 and dot(eL, kv) == 0
Jc = sp.Matrix([J0, J1, J2, w * J0 / K])          # conserved: w J0 = K J3
assert dot(kv, Jc) == 0 and sp.simplify(dot(eL, Jc) - m * J0 / K) == 0
Jn = sp.Matrix([J0, J1, J2, 0])                    # not conserved
assert sp.limit(sp.Abs(dot(eL, Jn)).subs({J0: 1, K: 1}), m, 0) == sp.oo
# Stueckelberg: the mass term of A - d(theta) is unchanged by A -> A + d(lambda), theta -> theta + lambda
A, T, L = sp.symbols("A T L")
assert sp.expand(((A + L) - (T + L))**2 - (A - T)**2) == 0

# Massive spin 2 at rest: five polarizations, and their sum in the form (PP+PP)/2 - PP/3.
def s(i, j, v):
    x = sp.zeros(4, 4)
    x[i, j] = x[j, i] = v
    return x


h2 = 1 / sp.sqrt(2)
pol = [s(1, 2, h2), s(1, 3, h2), s(2, 3, h2), sp.diag(0, 1, -1, 0) * h2, sp.diag(0, -1, -1, 2) / sp.sqrt(6)]
P = sp.diag(0, 1, 1, 1)
for i in range(4):
    for j in range(4):
        for p in range(4):
            for q in range(4):
                lhs = sum(e[i, j] * e[p, q] for e in pol)
                rhs = (P[i, p] * P[j, q] + P[i, q] * P[j, p]) / sp.Integer(2) - P[i, j] * P[p, q] / 3
                assert sp.simplify(lhs - rhs) == 0

# Exchange between conserved sources: massless coefficient 1/2 of the traces, massive 1/3.
def exchange(S, U, third):
    tr = lambda X: sum(eta[i, i] * X[i, i] for i in range(4))
    full = sum((eta * S * eta).multiply_elementwise(U))
    return sp.simplify(full - third * tr(S) * tr(U))


dust = sp.diag(1, 0, 0, 0)                          # static body
light = sp.diag(1, 0, 0, 1)                         # light along z, traceless
half, third = sp.Rational(1, 2), sp.Rational(1, 3)
assert exchange(dust, dust, half) == half and exchange(dust, dust, third) == sp.Rational(2, 3)
assert exchange(light, dust, half) == exchange(light, dust, third) == 1
fitted = exchange(dust, dust, half) / exchange(dust, dust, third)   # G fitted to static bodies
assert fitted == sp.Rational(3, 4)                  # light deflection ratio
assert exchange(dust, dust, third) != exchange(dust, dust, half)
# vector: no such step, the coefficient of J.J' does not depend on m for conserved currents
q0, qz = sp.symbols("q0 qz")
J = sp.Matrix([J0, J1, J2, q0 * J0 / qz])
kq = sp.Matrix([q0, 0, 0, qz])
assert dot(kq, J) == 0
assert sp.simplify(dot(J, J) + dot(kq, J)**2 / m**2 - dot(J, J)) == 0
print("PASS R269 F03: mass and the massless limit")

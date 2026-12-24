"""R224/F05: the countermodels used only in the premise matrix."""
from sympy import Function, Rational as R, diff, simplify, sqrt, symbols

t = symbols("t")
c, k1, k2, A1, N0, q, m, m2, q1, q2 = symbols("c k1 k2 A N0 q m m2 q1 q2", positive=True)
Z = Function("Z")(t)
a = symbols("a")
# C1: anisotropic inertia along the field direction
N = Function("N", positive=True)(Z)
L = -A1 * sqrt(N**2 - Z.diff(t) ** 2 / c**2) + k1 * A1 / c**2 * Z.diff(t) ** 2 / 2
eq = diff(L.diff(Z.diff(t)), t) - L.diff(Z)
rest = eq.subs(Z.diff(t, 2), a).subs(Z.diff(t), 0).doit()
expected = a * A1 / c**2 * (1 / sqrt(N**2) + k1) + A1 * diff(sqrt(N**2), Z)
assert simplify(rest - expected) == 0
geo = -c**2 * N * diff(N, Z)
acc = geo / (1 + k1 * N)
assert simplify(rest.subs(a, acc)) == 0
assert simplify(acc - acc.subs(k1, k2)) != 0
assert simplify(acc.subs(k1, 0) - geo) == 0
# C5: second field, h = delta
chi = Function("chi")(Z)
B = symbols("B", positive=True)
acc5 = lambda A, Q: -c**2 * N / A * diff(A * N + Q * chi, Z)
d = acc5(A1, q1) - acc5(B, q2)
assert simplify(d + c**2 * N * (q1 / A1 - q2 / B) * diff(chi, Z)) == 0
assert simplify(d.subs({q1: q * A1, q2: q * B})) == 0      # charge proportional to A: universal
# P1': the boost defect L(v') dt'/dt - L(v) must be affine in v (K = 1, u = 3/5).
v, B0, C0, mu = symbols("v B C mu")
u = R(3, 5)


def second_derivative_of_defect(L_of_v):
    D = L_of_v((v - u) / (1 - u * v)) * (1 - u * v) / sqrt(1 - u**2) - L_of_v(v)
    return diff(D, v, 2).subs({v: R(1, 7), A1: 2, B0: 5, C0: 7, mu: 1}).evalf(40, chop=True)


assert abs(second_derivative_of_defect(lambda w: -A1 * sqrt(1 - w**2) + B0 + C0 * w)) < 1e-30
assert abs(second_derivative_of_defect(lambda w: -A1 * sqrt(1 - w**2) + mu * w**2 / 2)) > 1e-3   # C1 excluded
# C0: Galilean coupling with free q/m
g = symbols("g")
assert simplify(-(q1 / m) * g - (-(q2 / m2) * g)) != 0
print("PASS F05")

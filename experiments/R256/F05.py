"""R256 F05: fluid, chain, matrix, measured constants."""
from sympy import Matrix, symbols, coth, series, simplify, sqrt, Rational as R, eye, zeros, diff, Function

# volume-only energy: no shear modulus
a, b, K = symbols("a b K")
h = Matrix(3, 3, symbols("h0:9"))
F = eye(3) + a * h
W = K / 2 * (F.det() - 1) ** 2
Q = diff(W, a, 2).subs(a, 0)
assert simplify(Q - K * h.trace() ** 2) == 0
shear = {s: 0 for s in h}
shear[h[0, 1]] = shear[h[1, 0]] = 1
assert Q.subs(shear) == 0
assert W.subs(shear).subs(a, 1) != 0  # negative control: finite shear changes the volume

# Langevin
x = symbols("x")
ser = series(coth(x) - 1 / x, x, 0, 6).removeO()
assert ser.coeff(x, 1) == R(1, 3) and ser.coeff(x, 3) == R(-1, 45)

# membrane strain is second order in deflection
w, l = symbols("w l", positive=True)
strain = sqrt(1 + (w / l) ** 2) - 1
assert series(strain, w, 0, 4).removeO() == w**2 / (2 * l**2)

# Foppl scaling: strain ~ s^2, energy ~ s^4
y1, y2, sc = symbols("y1 y2 sc")
u1, u2, ww = (Function(n)(y1, y2) for n in ("u1", "u2", "ww"))
def strain_(a1, a2, b):
    U, X = [a1, a2], [y1, y2]
    return Matrix(2, 2, lambda i, j: (diff(U[i], X[j]) + diff(U[j], X[i])) / 2 + diff(b, X[i]) * diff(b, X[j]) / 2)
assert (strain_(sc**2 * u1, sc**2 * u2, sc * ww) - sc**2 * strain_(u1, u2, ww)).expand() == zeros(2)
assert (strain_(sc * u1, sc * u2, sc * ww) - sc * strain_(u1, u2, ww)).expand() != zeros(2)

# MgO
C11, C12, C44 = R(2970, 10), R(952, 10), R(1557, 10)
assert C12 - C44 == R(-605, 10)
err2 = R(7, 10) ** 2 + R(5, 10) ** 2
assert (C12 - C44) ** 2 > 100 * err2 and R(8, 10) ** 2 < err2 < R(9, 10) ** 2
assert abs(2 * C44 / (C11 - C12) - R(154, 100)) < R(1, 200)
assert C11 - C12 > 0 and C11 + 2 * C12 > 0 and C44 > 0
print("F05 ok")

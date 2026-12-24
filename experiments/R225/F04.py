"""Exact finite-dimensional controls for R225/F04."""
from sympy import I, Rational, Matrix, eye, zeros, sqrt, simplify
from sympy.physics.quantum import TensorProduct as T

X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = Matrix([[1, 0], [0, -1]])
I2 = eye(2)
psi = Matrix([1, I]) / sqrt(2)
xi = Matrix([1, 0])
Psi = T(psi, xi)
ex = lambda M, v: simplify((v.H * M * v)[0])
norm2 = lambda v: simplify((v.H * v)[0])

c_half = abs(ex(Z * X - X * Z, psi)) / 2
assert c_half == 1
assert ex(I2, psi) - ex(Z, psi)**2 == 1 and ex(I2, psi) - ex(X, psi)**2 == 1

# sharp Z measurement by CNOT
U = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
assert U.H * U == eye(4)
NA = U.H * T(I2, Z) * U - T(Z, I2)
DB = U.H * T(X, I2) * U - T(X, I2)
eps2, eta2 = norm2(NA * Psi), norm2(DB * Psi)
assert eps2 == 0 and eta2 == 2 and sqrt(eps2 * eta2) < c_half
dA = dB = 1
assert sqrt(eps2 * eta2) + sqrt(eps2) * dB + dA * sqrt(eta2) >= c_half

# no interaction, meter always reads 1
eps2n = norm2((T(I2, I2) - T(Z, I2)) * Psi)
eta2n = norm2(zeros(4, 4) * Psi)
assert eps2n == 2 and eta2n == 0

# unbiasedness cannot be dropped: sharp Z, X output fixed at 0
eps2x = norm2((zeros(4, 4) - T(X, I2)) * Psi)
assert eps2 == 0 and eps2x == 1 and sqrt(eps2 * eps2x) < c_half

# unbiased joint four-outcome measurement
outs = [(a, b) for a in (1, -1) for b in (1, -1)]
E = {o: (I2 + (o[0] * Z + o[1] * X) / sqrt(2)) / 4 for o in outs}
assert simplify(sum(E.values(), zeros(2, 2))) == I2
for M in E.values():
    assert all(ev >= 0 for ev in M.eigenvals())
mean_a = simplify(sum((o[0] * sqrt(2) * M for o, M in E.items()), zeros(2, 2)))
mean_b = simplify(sum((o[1] * sqrt(2) * M for o, M in E.items()), zeros(2, 2)))
assert mean_a == Z and mean_b == X                      # unbiased for all states
var_a = sum(2 * ex(M, psi) for M in E.values()) - ex(Z, psi)**2
var_b = sum(2 * ex(M, psi) for M in E.values()) - ex(X, psi)**2
assert simplify(var_a) == 2 and simplify(var_b) == 2    # product of spreads = c = 2
assert simplify(var_a - 1) * simplify(var_b - 1) == c_half**2
print('PASS R225/F04')

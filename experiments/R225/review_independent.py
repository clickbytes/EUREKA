"""Independent exact checks for the R225 review. No author code is imported."""
from sympy import (I, Rational, Matrix, Sum, Symbol, diag, diff, exp, eye, factorial,
                   hermite, integrate, oo, pi, simplify, sin, sqrt, symbols, zeta)
from sympy.physics.quantum import TensorProduct as T

x, k = symbols('x k', real=True)


# F01: Hermite states give (n + 1/2)^2, so only n = 0 saturates.
for n in range(4):
    g = hermite(n, x) * exp(-x**2 / 2) / sqrt(2**n * factorial(n) * sqrt(pi))
    norm = integrate(g**2, (x, -oo, oo))
    vx = integrate(x**2 * g**2, (x, -oo, oo))
    vk = integrate(diff(g, x)**2, (x, -oo, oo))
    assert simplify(norm) == 1
    assert simplify(vx * vk - (n + Rational(1, 2))**2) == 0

# F03, half line with psi(0) != 0: a state strictly below 1/2.
h2 = 4 * exp(-x**2) / sqrt(pi)                    # |psi|^2 on x >= 0
assert integrate(h2 / 2, (x, 0, oo)) == 1
h2 = h2 / 2
mean = integrate(x * h2, (x, 0, oo))
vx = simplify(integrate(x**2 * h2, (x, 0, oo)) - mean**2)
vk = simplify(integrate(x**2 * h2, (x, 0, oo)))   # |psi'|^2 = x^2 |psi|^2
assert simplify(vx * vk - (1 - 2 / pi) / 4) == 0
assert (vx * vk).evalf() < Rational(1, 4)

# F03, Dirichlet ground state on [0,1]: the self-adjoint periodic extension K_0
# has coefficients |c_n|^2 = 8/(pi^2 (4n^2-1)^2).  Its spectral variance is pi^2.
n = Symbol('n', integer=True)
for j in (0, 1, 2, -3):
    c = integrate(sqrt(2) * sin(pi * x) * exp(-2 * pi * I * j * x), (x, 0, 1))
    assert simplify(c * c.conjugate() - 8 / (pi**2 * (4 * j**2 - 1)**2)) == 0
# n^2/(4n^2-1)^2 = [1/(2n-1) + 1/(2n+1)]^2 / 16
assert simplify(n**2 / (4 * n**2 - 1)**2
                - (1 / (2 * n - 1) + 1 / (2 * n + 1))**2 / 16) == 0
odd = Rational(3, 4) * zeta(2)                    # sum of 1/(2n-1)^2, n >= 1
telescope = 1                                     # sum of 2/(4n^2-1), n >= 1
assert simplify(1 / (2 * n - 1) - 1 / (2 * n + 1) - 2 / (4 * n**2 - 1)) == 0
half = (odd + (odd - 1) + telescope) / 16
assert simplify(half - pi**2 / 64) == 0
spectral_var = 2 * half * (8 / pi**2) * 4 * pi**2
direct_var = integrate((diff(sqrt(2) * sin(pi * x), x))**2, (x, 0, 1))
assert simplify(spectral_var - direct_var) == 0 and simplify(direct_var - pi**2) == 0

# M1 import in 1+1 without parity: p = lam*k + kap*omega, massless omega = |k|.
# A state with momentum amplitude on [-2,-1] has finite Delta x and p = 0.
a = (k + 2)**2 * (k + 1)**2
nrm = integrate(a**2, (k, -2, -1))
vx = integrate(diff(a, k)**2, (k, -2, -1)) / nrm
assert nrm > 0 and 0 < vx < oo
lam = kap = 1
p_of_k = lam * k + kap * (-k)                     # |k| = -k on the support
assert p_of_k == 0

# F02: dust identity for a concrete Gaussian with a chirped phase S = q x^2/2.
s, l = symbols('s l', positive=True)
q = symbols('q', real=True)
r = exp(-x**2 / (4 * s**2)) / sqrt(sqrt(2 * pi) * s)
psi = r * exp(I * q * x**2 / (2 * l))
lhs = integrate(simplify(l**2 * diff(psi, x) * diff(psi.conjugate(), x)), (x, -oo, oo))
rhs = integrate(q**2 * x**2 * r**2, (x, -oo, oo)) + l**2 * integrate(diff(r, x)**2, (x, -oo, oo))
assert simplify(lhs - rhs) == 0

# F05: every allowed Gaussian covariance is a pure-Gaussian covariance plus a
# positive matrix, so the model is a mixture of Gaussian wave functions.
gam = Matrix([[3, 1], [1, 2]])
lamv = Rational(1)
pure = gam * (lamv / 2) / sqrt(gam.det())
assert simplify(pure.det() - lamv**2 / 4) == 0
rest = simplify(gam - pure)
assert rest[0, 0] > 0 and simplify(rest.det()) > 0

# F04: unbiasedness cannot be dropped.  Sharp Z plus a constant X output.
X = Matrix([[0, 1], [1, 0]])
Z = diag(1, -1)
psi_y = Matrix([1, I]) / sqrt(2)
meter = Matrix([1, 0])
Psi = T(psi_y, meter)
cnot = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
NA = cnot.H * T(eye(2), Z) * cnot - T(Z, eye(2))
NB = -T(X, eye(2))                                # output of X is always 0
eps_a = sqrt(simplify(((NA * Psi).H * (NA * Psi))[0]))
eps_b = sqrt(simplify(((NB * Psi).H * (NB * Psi))[0]))
c = abs((psi_y.H * (Z * X - X * Z) * psi_y)[0])
assert eps_a == 0 and eps_b == 1 and eps_a * eps_b < c / 2

print('PASS R225 independent review')

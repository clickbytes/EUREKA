"""R284 F03: charge count, flux-frequency product, quartet control."""
import sympy as sp

e, h, V = sp.symbols('e h V', positive=True)


def f(n):
    return n * e * V / h


def flux(n):
    return h / (n * e)


for n in (2, 4):
    assert sp.simplify(flux(n) * f(n) / V) == 1
assert sp.simplify(f(4) - 2 * f(2)) == 0
assert sp.simplify(flux(2) * f(4) / V) == 2          # negative control: unlike objects

# [N, Psi] = -Ne Psi for a product of two fermion annihilators
a = sp.Matrix([[0, 1], [0, 0]])
I2, Z = sp.eye(2), sp.diag(1, -1)
c1 = sp.kronecker_product(a, I2)
c2 = sp.kronecker_product(Z, a)
N = c1.T * c1 + c2.T * c2
P = c1 * c2
assert P != sp.zeros(4)
assert N * P - P * N == -2 * P
assert N * c1 - c1 * N == -c1
print('F03 ok')

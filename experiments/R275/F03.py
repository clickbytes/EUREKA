#!/usr/bin/env python
"""R275/F03: fields. Free lattice field mode by mode; degenerate potentials; interaction."""
from sympy import symbols, Matrix, Rational, sqrt, diag, expand, eye, zeros

# ring of four sites: local action <-> four independent oscillators
m2 = symbols('m2', positive=True)
W = Matrix(4, 4, lambda i, j: 0)
for i in range(4):
    W[i, i] = 2 + m2
    W[i, (i + 1) % 4] -= 1
    W[i, (i - 1) % 4] -= 1
h = Rational(1, 2)
r = 1 / sqrt(2)
O = Matrix([[h, h, h, h], [r, 0, -r, 0], [0, r, 0, -r], [h, -h, h, -h]]).T
assert O.T * O == eye(4)
D = (O.T * W * O).expand()
assert D == diag(m2, m2 + 2, m2 + 2, m2 + 4)
assert W[0, 2] == 0  # local: no second-neighbour coupling
# control: frequencies omega_k (not omega_k^2 polynomial) give a non-local coupling
s = [sqrt(1), sqrt(3), sqrt(3), sqrt(5)]
Wn = (O * diag(*[v**3 for v in s]) * O.T).expand()
assert Wn[0, 2] != 0

# Maxwell in potential variables: velocity Hessian of -F^2/4 has rank 3, not 4
a = symbols('a0:4')       # time derivatives of A0..A3
g = symbols('g1:4')       # spatial gradient of A0
b = symbols('b1:4')       # magnetic field (no velocities)
L = sum((a[i + 1] - g[i])**2 for i in range(3)) / 2 - sum(v**2 for v in b) / 2
Hs = Matrix(4, 4, lambda i, j: L.diff(a[i]).diff(a[j]))
assert Hs.rank() == 3
print('PASS F03')

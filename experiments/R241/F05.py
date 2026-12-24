"""R241 F05: superselection under a permutation-symmetric Hamiltonian; bound arithmetic."""
import itertools
import sympy as sp

d = 3
P = sp.zeros(d*d)
for i, j in itertools.product(range(d), repeat=2):
    P[j*d+i, i*d+j] = 1
M = sp.Matrix(d*d, d*d, lambda i, j: (i*j + 2*i + 3*j) % 7)
M = M + M.T
H = M + P*M*P
S, A = (sp.eye(9) + P)/2, (sp.eye(9) - P)/2
assert H*P == P*H
assert S*H*A == sp.zeros(9) and S*H**3*A == sp.zeros(9)
assert S*M*A != sp.zeros(9)          # control: a Hamiltonian that tells particles apart mixes
# VIP-2 quon translation: 1+q = beta^2 = 2*(beta^2/2)
assert 2*sp.Rational(247, 100)*sp.Rational(1, 10**43) == sp.Rational(494, 100)*sp.Rational(1, 10**43)
print('PASS F05')

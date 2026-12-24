"""R244/F03 exact checks: density and the sign of the frequency."""
from sympy import I, Matrix, eye, zeros, symbols, sqrt, expand, factor_list, Poly, exp, diff, pi, simplify, Rational, conjugate
from sympy.physics.matrices import msigma

kx, ky, kz, K, E = symbols('kx ky kz kappa E', real=True)
Q = E**2 - kx**2 - ky**2 - kz**2 - K**2
# Q is irreducible over C (massive), so a polynomial vanishing on E=+omega vanishes on E=-omega
fl = factor_list(Q, extension=I)[1]
assert len(fl) == 1 and fl[0][1] == 1
assert len(factor_list(E**2 - kx**2 - ky**2 - K**2, extension=I)[1]) == 1
# negative control: massless in one dimension it does factor
assert len(factor_list(E**2 - kx**2)[1]) == 2

# first-order Hermitian case: continuity and trace
s = [msigma(1), msigma(2), msigma(3)]; Z = zeros(2); U = eye(2)
blk = lambda a, b, c, d: Matrix.vstack(Matrix.hstack(a, b), Matrix.hstack(c, d))
al = [blk(Z, x, x, Z) for x in s]; be = blk(U, Z, Z, -U)
h = al[0]*kx + al[1]*ky + al[2]*kz + be*K
assert h.trace() == 0 and h.H == h
# Klein-Gordon density is not positive with positive frequencies only (c = kappa = 1)
x, t = symbols('x t', real=True)
psi = exp(-I*t) + exp(I*(sqrt(8)*x - 3*t))/2
rho = I*(conjugate(psi)*diff(psi, t) - psi*conjugate(diff(psi, t)))
val = simplify(rho.subs({t: 0, x: pi/sqrt(8)}).expand(complex=True))
assert val == -Rational(1, 2)
# KG residual of the witness
assert simplify(diff(psi, t, 2) - diff(psi, x, 2) + psi) == 0
# the null component density of KG is the plain norm of the three-component form
k1, k2, k3, w = symbols('k1 k2 k3 w', real=True)
u = Matrix([K, -(w+k3), -(k1+I*k2)])
assert expand((u.H*u)[0] - (K**2 + (w+k3)**2 + k1**2 + k2**2)) == 0
print('PASS F03')

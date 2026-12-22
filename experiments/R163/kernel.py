"""Exact scalar-superpotential kernel for R163 arm 4."""
import sympy as s

q = s.symbols('q0:4', real=True)
eta = s.diag(-1, 1, 1, 1)
eta_inv = eta
phi = s.Function('phi')(*q)
partial = lambda expr, i: s.diff(expr, q[i])
box = sum(eta_inv[i,i]*s.diff(phi, q[i], 2) for i in range(4))

# Delta T^{mu nu} = (partial^mu partial^nu - eta^{mu nu} box) phi.
dT = s.MutableDenseMatrix(4,4, lambda i,j:
    eta_inv[i,i]*eta_inv[j,j]*s.diff(phi,q[i],q[j]) - eta[i,j]*box)
assert dT == dT.T
for nu in range(4):
    div = s.simplify(sum(partial(dT[mu,nu],mu) for mu in range(4)))
    assert div == 0

# On horizontal slices, Delta T00=spatial Laplacian(phi) and Delta T0i
# are spatial divergences. Compact support makes every integrated charge zero.
assert s.simplify(dT[0,0] - sum(s.diff(phi,q[i],2) for i in range(1,4))) == 0
for i in range(1,4):
    assert s.simplify(dT[0,i] + s.diff(s.diff(phi,q[0]),q[i])) == 0

# Nontrivial local witness: a test germ with nonzero spatial Laplacian.
local = q[1]**2 + q[2]**2 + q[3]**2
assert sum(s.diff(local,q[i],2) for i in range(1,4)) == 6
print('PASS symmetric compact-potential kernel, exact divergence cancellation, and zero energy/three-momentum charges')

"""R260 F01 exact checks: flat directions, dispersion, countermodels."""
import sympy as sp

x, y, z, k, v, lam, eps, c = sp.symbols("x y z k v lambda epsilon c", positive=True)
phi = sp.Matrix([x, y, z])
f = sp.Function("f")
V = f(x**2 + y**2 + z**2)
T = [sp.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]),
     sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
     sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])]
grad = sp.Matrix([V.diff(q) for q in phi])
for t in T:
    assert sp.simplify(grad.dot(t*phi)) == 0
    # derivative of the identity: H T phi + T^t grad = 0
    assert (sp.hessian(V, list(phi))*(t*phi) + t.T*grad).applyfunc(sp.simplify) == sp.zeros(3, 1)
W = lam/4*(x**2 + y**2 + z**2 - v**2)**2
M = sp.hessian(W, list(phi)).subs({x: 0, y: 0, z: v})
assert M == sp.diag(0, 0, 2*lam*v**2)
assert sp.Matrix.hstack(*[t*sp.Matrix([0, 0, v]) for t in T]).rank() == 2

# mixing with a massive mode leaves c^2 = G_ff/K_ff at leading order
m2, gff, gfm, gmm, s = sp.symbols("m2 gff gfm gmm s", positive=True)
det = sp.Matrix([[(gff - s)*k**2, gfm*k**2], [gfm*k**2, m2 + (gmm - s)*k**2]]).det()
assert sp.expand(det).coeff(k, 2) == sp.expand(m2*(gff - s))

def omega2_pairs(N, n, J):
    """sum_r J(r)(1-cos kr) on a ring, k = 2 pi n/N."""
    return sp.nsimplify(sum(J(r)*(1 - sp.cos(2*sp.pi*n*r/N)) for r in range(1, N)))

g = sp.Symbol("g", positive=True)
for N in (4, 6, 12):
    for n in range(1, N):
        assert sp.simplify(omega2_pairs(N, n, lambda r: g/N) - g) == 0      # all-to-all: gap
    assert omega2_pairs(N, 0, lambda r: g/N) == 0                            # flat direction
# negative control: nearest neighbour is not constant in k
nn = lambda N: (lambda r: 1 if r in (1, N - 1) else 0)
assert omega2_pairs(12, 1, nn(12)) != omega2_pairs(12, 6, nn(12))
assert sp.limit(2*(1 - sp.cos(k))/k**2, k, 0) == 1

# explicit breaking
r, th = sp.symbols("r theta")
U = lam/4*(r**2 - v**2)**2 - eps*r*sp.cos(th)
assert sp.expand(U.diff(r).subs(th, 0) - (lam*r*(r**2 - v**2) - eps)) == 0
assert sp.simplify(U.diff(th, 2).subs(th, 0)/r**2 - eps/r) == 0
# discrete symmetry: double well
Z = lam/4*(x**2 - v**2)**2
assert Z.diff(x, 2).subs(x, v) == 2*lam*v**2
# friction: no oscillation at small k
w, gam = sp.symbols("omega gamma", positive=True)
disc = gam**2 - 4*c**2*k**2
assert disc.subs({gam: 1, c: 1, k: sp.Rational(1, 10)}) > 0
root = sp.I*(-gam + sp.sqrt(disc))/2
assert sp.simplify(root**2 + sp.I*gam*root - c**2*k**2) == 0
assert sp.series(-gam/2 + sp.sqrt(disc)/2, k, 0, 3).removeO() == -c**2*k**2/gam
# inertia that vanishes like the stiffness leaves a gap
s2 = sp.Symbol("s2")
for q in (sp.pi/3, sp.pi/2, sp.pi):
    khat = 2*(1 - sp.cos(q))
    assert khat != 0 and sp.solve(khat*s2 - khat, s2) == [1]
# negative control: constant inertia gives omega^2 = khat -> 0
assert sp.limit(2*(1 - sp.cos(k)), k, 0) == 0
print("ok F01")

"""R223/F02: velocity matching, exact."""
import sympy as sp

k1, k2, lam, sig, mu, m, a = sp.symbols("k1 k2 lam sig mu m a", positive=True)
k = sp.Matrix([k1, k2])
r = sp.sqrt(k1**2 + k2**2)
W = sp.sqrt(mu**2 + r**2)
vW = sp.Matrix([sp.diff(W, x) for x in k])
zero = lambda M: all(sp.simplify(x) == 0 for x in M)

# (Dq)^T grad W = 0 for constant and radial offsets, not for a generic q
assert zero((sig * k / r).jacobian(k).T * vW)
assert zero(sp.Matrix([sig, 2 * sig]).jacobian(k).T * vW)
assert not zero((r * k).jacobian(k).T * vW)  # negative control

# radial offset: dE/d|p| = W'
x = sp.symbols("x", positive=True)
Wx = sp.sqrt(mu**2 + x**2)
assert sp.simplify(sp.diff(lam * Wx, x) / sp.diff(lam * x + sig, x) - Wx.diff(x)) == 0
# nonlinear energy E = a w^2 with g' = f'(W)
gprime = 2 * a * Wx
assert sp.simplify(sp.diff(a * Wx**2, x) / gprime - Wx.diff(x)) == 0
assert sp.diff(gprime, x) != 0

# known relativistic particle: p = (m/mu) k
P = m / mu * k
H = sp.sqrt(m**2 + P.dot(P))
assert zero(P / H - k / W)
assert not zero((2 * P) / sp.sqrt(m**2 + 4 * P.dot(P)) - k / W)  # negative control
# massless: any magnitude keeps the unit velocity
g = 1 + r**3
P = g * k / r
assert zero(P / sp.sqrt(sp.factor(P.dot(P))) - k / r)
print("PASS R223 F02")

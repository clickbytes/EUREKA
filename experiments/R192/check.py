"""R192. Exact identities for a calibrated cubic transition and smooth joins."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. Positive calibrated ratios to B. Scale x by a positive constant.
mu, L, R, V, scale = sp.symbols("mu L R V scale", positive=True)
y, K = sp.symbols("y K", real=True)
M2 = mu**2+V
M3 = mu**3+3*mu*V+K
X, Y, Z = 1/mu, M2/mu, M3/mu
equal(Y/X-1/X**2, V)
equal(Z/X-3*Y/X**2+2/X**3, K)
equal(Z.subs({V: 0, K: 0}), mu**2)
equal(Z.subs({mu: scale*mu, V: scale**2*V, K: scale**3*K}), scale**2*Z)

# F02. Average the two nonnegative cubic polynomials on [-L,R].
def average(polynomial):
    coefficients = sp.Poly(polynomial, y)
    return sum(coefficients.nth(i)*v for i, v in enumerate((1, 0, V, K)))


lower = V*(V/L-L)
upper = V*(R-V/R)
equal(average((y+L)*(y-V/L)**2), K-lower)
equal(average((R-y)*(y+V/R)**2), upper-K)
equal(upper-lower, V*(L+R)*(1-V/(L*R)))

# F03. Two atomic laws of equal mean and variance produce a four-node law.
def pair(d, e):
    return [(-d, e/(d+e)), (e, d/(d+e))]


left, right = pair(L, V/L), pair(V/R, R)
for law, third in [(left, lower), (right, upper)]:
    for degree, target in enumerate((1, 0, V, third)):
        equal(sum(w*z**degree for z, w in law), target)
mix = (upper-K)/(upper-lower)
equal(mix*lower+(1-mix)*upper, K)
# Cardinal weights of each ramp can be signed. Check their exact cancellation.
nodes = (-L, -V/R, V/L, R)
eps = sp.symbols("eps", positive=True)
basis = [sp.prod((y-t)/(z-t) for i, t in enumerate(nodes) if i != j)
         for j, z in enumerate(nodes)]
ramp_means = sp.symbols("c0:4", real=True)
weights = sp.symbols("w0:4", positive=True)
waits = [w-eps*c for w, c in zip(weights, ramp_means)]
for j, h in enumerate(basis):
    for i, z in enumerate(nodes):
        equal(h.subs(y, z), int(i == j))
    equal(eps*ramp_means[j]+sum(t*h.subs(y, z) for t, z in zip(waits, nodes)),
          weights[j])
for degree in range(4):
    equal(sum(h*z**degree for h, z in zip(basis, nodes)), y**degree)

# F04. Continuous piecewise linear controls. Each half-band is traversed twice.
rat = sp.Rational
band = {L: sp.S.Half, R: sp.S.Half, V: rat(1, 8), mu: 1}
equal(lower.subs(band), -rat(1, 32))
equal(upper.subs(band), rat(1, 32))
equal(Z.subs(K, lower).subs(band), rat(43, 32))
equal(Z.subs(K, upper).subs(band), rat(45, 32))
levels = [rat(n, 4) for n in (-2, -1, 1, 2)]
waits = [rat(n, 72) for n in (7, 24, 8, 15)]
for sign in (-1, 1):
    for degree, expected in enumerate((1, 0, rat(1, 8), sign*rat(1, 96))):
        ramp = sp.integrate((sign*y)**degree, (y, -sp.S.Half, sp.S.Half))/4
        dwell = sum(w*(sign*z)**degree for z, w in zip(levels, waits))
        equal(ramp+dwell, expected)
    observed = Z.subs(band).subs(K, sign*rat(1, 96))
    equal(observed, rat(11, 8)+sign*rat(1, 96))
    require(rat(43, 32) < observed < rat(45, 32))

asymmetric = {L: rat(1, 4), R: 1, V: rat(3, 16)}
equal(lower.subs(asymmetric), rat(3, 32))
equal(upper.subs(asymmetric), rat(39, 256))

# F05. The redundant response has the same calibrated ratio on both paths.
equal((1+M2)/(2*mu), (X+Y)/2)
equal(((X+Y)/2).subs(band), rat(17, 16))
scale = rat(3, 2)
equal(rat(11, 8)/scale**2, rat(11, 18))
equal(2*scale*rat(17, 16)/(1+scale**2), rat(51, 52))
print("R192 F01–F05: cubic moments, bounds, interpolation, mirrored histories and redundancy PASS")

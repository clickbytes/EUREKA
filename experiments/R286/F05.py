"""R286/F05: quantised circulation against conservation of circulation (exact)."""
import sympy as sp

r, phi, t, Om, hbar, m = sp.symbols("r phi t Omega hbar m", positive=True)
# classical rigid rotation: a steady Euler flow whose circulation takes any value
x, y = sp.symbols("x y")
u = [-Om * y, Om * x]
a = [u[0] * sp.diff(u[i], x) + u[1] * sp.diff(u[i], y) for i in range(2)]
assert sp.diff(a[1], x) - sp.diff(a[0], y) == 0
G = sp.integrate((-Om * sp.sin(phi)) * (-sp.sin(phi)) + (Om * sp.cos(phi)) * sp.cos(phi),
                 (phi, 0, 2 * sp.pi))
assert G == 2 * sp.pi * Om
# single-valued field e^{i theta}: theta = n phi + any periodic function
n = sp.Symbol("n", integer=True)
theta = n * phi + sp.sin(3 * phi) * sp.cos(t) + t * sp.cos(phi)
gam = hbar / m * sp.integrate(sp.diff(theta, phi), (phi, 0, 2 * sp.pi))
assert sp.simplify(gam - 2 * sp.pi * hbar * n / m) == 0 and sp.diff(gam, t) == 0
# negative control: a field that is not single valued need not give a whole number
half = hbar / m * sp.integrate(sp.Rational(1, 2), (phi, 0, 2 * sp.pi))
assert sp.simplify(half / (2 * sp.pi * hbar / m)) == sp.Rational(1, 2)

# Madelung: the quantum pressure term in the acceleration is a gradient
X, Y = sp.symbols("X Y")
amp = 1 + X**2 + X * Y**2
Q = -(hbar**2 / (2 * m)) * (sp.diff(amp, X, 2) + sp.diff(amp, Y, 2)) / amp
f = [-sp.diff(Q, X) / m, -sp.diff(Q, Y) / m]
assert sp.cancel(sp.diff(f[1], X) - sp.diff(f[0], Y)) == 0

print("PASS F05")

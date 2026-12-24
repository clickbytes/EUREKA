"""F02: Newtonian dust."""
import sympy as sp
from common import zero, nonzero

t = sp.symbols("t")
G, rho0, mu, kap, h = sp.symbols("G rho0 mu kappa h", positive=True)
a = sp.Function("a")(t)
x = sp.Matrix(sp.symbols("x y z"))
H = a.diff(t) / a
rho = rho0 / a**3

# Material acceleration of v = H(x - X) + Xdot; the frame X(t) drops out of the divergence.
X = sp.Matrix([sp.Function(n)(t) for n in ("X", "Y", "Z")])
v = H * (x - X) + X.diff(t)
acc = v.diff(t) + v.jacobian(x) * v
div = sum(acc[i].diff(x[i]) for i in range(3))
zero(div - 3 * a.diff(t, 2) / a)
zero(rho.diff(t) + 3 * H * rho)                      # continuity

# First integral is exact and includes turning points.
add = -4 * sp.pi * G * rho0 / (3 * a**2)
I = a.diff(t)**2 - 8 * sp.pi * G * rho0 / (3 * a)
zero(I.diff(t).subs(a.diff(t, 2), add))

# Negative control: created dust, rho constant, gives the opposite sign for H^2.
rc = sp.symbols("rc", positive=True)
J = a.diff(t)**2 + 4 * sp.pi * G * rc * a**2 / 3
zero(J.diff(t).subs(a.diff(t, 2), -4 * sp.pi * G * rc * a / 3))
nonzero((a.diff(t)**2 - 8 * sp.pi * G * rc * a**2 / 3).diff(t).subs(a.diff(t, 2), -4 * sp.pi * G * rc * a / 3))

# Anisotropy countermodel: scale factors (1,1,b), rho = rho0/b.
b = 1 + h * t - 2 * sp.pi * G * rho0 * t**2
zero(b.diff(t, 2) + 4 * sp.pi * G * (rho0 / b) * b)
zero((rho0 / b).diff(t) + (b.diff(t) / b) * (rho0 / b))
V = b**sp.Rational(1, 3)
nonzero((V.diff(t, 2) / V + 4 * sp.pi * G * (rho0 / b) / 3).subs({t: 0, h: 1, G: 1, rho0: 1}))

# Screened gravity: grad(lap Phi - mu^2 Phi) = 0 with -grad Phi = q x.
q = sp.symbols("q")
Phi = -q * x.dot(x) / 2
res = [(sum(Phi.diff(y, 2) for y in x) - mu**2 * Phi).diff(z) for z in x]
assert sp.solve(res, q, dict=True) == [{q: 0}]
Phi0 = -4 * sp.pi * G * rho0 / mu**2
zero(-mu**2 * Phi0 - 4 * sp.pi * G * rho0)

# D dimensions: a'' = -(Om G rho0/D) a^(1-D).
Om = sp.symbols("Om", positive=True)
for D in (1, 3, 4, 5):
    I = a.diff(t)**2 - 2 * Om * G * rho0 * a**(2 - D) / (D * (D - 2))
    zero(I.diff(t).subs(a.diff(t, 2), -Om * G * rho0 * a**(1 - D) / D))
I2 = a.diff(t)**2 + Om * G * rho0 * sp.log(a)
zero(I2.diff(t).subs(a.diff(t, 2), -Om * G * rho0 / (2 * a)))
print("PASS F02")

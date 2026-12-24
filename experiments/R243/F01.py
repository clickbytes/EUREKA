"""R243 F01 exact checks."""
import sympy as sp

T, n, th, g, B = sp.symbols("T n theta gamma B", positive=True)

# Flux balance at an interface: intensity n^2, transmitted cone sin(theta) < 1/n.
proj = lambda s: sp.integrate(2 * sp.pi * sp.sin(th) * sp.cos(th), (th, 0, sp.asin(s)))
assert sp.simplify(n**2 * proj(1 / n) - proj(1)) == 0
# Negative control: without the n^2 in the intensity the flux does not balance.
assert sp.simplify(proj(1 / n) - proj(1)).subs(n, 2) != 0

# Countermodel for CTT: interlaced jumps obey Clausius, differ at T = 1.
JA = lambda t: t if t <= 1 else t + 1
JB = lambda t: t if t < 1 else t + 1
grid = [sp.Rational(k, 10) for k in range(1, 31)]
assert all(JA(a) <= JB(b) and JB(a) <= JA(b) for a in grid for b in grid if a < b)
assert JA(1) != JB(1)

# Non-reciprocal countermodel: zero net flux at equal T, material-dependent J.
gx, gy = sp.symbols("gx gy", positive=True)
assert sp.simplify((1 / gx) * (gx * B) - (1 / gy) * (gy * B)) == 0
assert sp.simplify(gx * B - gy * B) != 0  # reciprocal filter would give a flux

# Energy density from channel intensity, D = 3, two polarisations.
w, c, J = sp.symbols("omega c J", positive=True)
S = lambda D: 2 * sp.pi**sp.Rational(D, 2) / sp.gamma(sp.Rational(D, 2))
u = 2 * S(3) / (2 * sp.pi * c) ** 3 * w**3 * J
assert sp.simplify(u - w**3 * J / (sp.pi**2 * c**3)) == 0
print("ok F01")

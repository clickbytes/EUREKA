"""F03: circulation steps, countermodels and phase-slip energies."""
import sympy as sp

x = sp.symbols("x", real=True)
h, hbar, m = sp.symbols("h hbar m", positive=True)
al = sp.symbols("alpha", real=True)
circ = lambda grad: sp.integrate(hbar*grad/m, (x, 0, 2*sp.pi))
unit = 2*sp.pi*hbar/m
for k in (-2, 0, 3):
    assert circ(k) == k*unit
# SGV: antiperiodic field
assert sp.exp(sp.I*sp.pi*2) == 1 and sp.exp(sp.I*2*sp.pi*sp.Rational(1, 2)) == -1
assert sp.simplify(circ(sp.Rational(1, 2)) - unit/2) == 0
# NZR: psi = sin(x/2) exp(i alpha x) is continuous and single valued, any alpha
psi = sp.sin(x/2)**4*sp.exp(sp.I*al*x)
assert psi.subs(x, 0) == 0 and psi.subs(x, 2*sp.pi) == 0
for order in range(4):          # value and three derivatives match across the node
    d_psi = sp.diff(psi, x, order)
    assert d_psi.subs(x, 0) == 0 and sp.simplify(d_psi.subs(x, 2*sp.pi)) == 0
assert sp.simplify(circ(al) - al*unit) == 0
# PHV: built-in gradient b
b = sp.symbols("b", real=True)
assert sp.simplify(circ(1 - b) - (1 - b)*unit) == 0
# NZA: winding changes only through a zero
t = sp.symbols("t", real=True)
path = (1 - t)*sp.exp(sp.I*x) + t
assert sp.solve(sp.Eq(1 - t, t), t) == [sp.Rational(1, 2)]
assert sp.simplify(path.subs({t: sp.Rational(1, 2), x: sp.pi})) == 0
def winding(tv):
    z = sp.symbols("z")
    poly = sp.Poly((1 - tv)*z + tv, z)
    return sum(1 for r in sp.roots(poly) if abs(r) < 1)
assert winding(sp.Rational(1, 4)) == 1 and winding(sp.Rational(3, 4)) == 0

# dark soliton: a state with a node, finite energy as the length grows
n, g, y = sp.symbols("n g y", positive=True)
xi = hbar/sp.sqrt(m*g*n)
s = sp.sqrt(n)*sp.tanh(x/xi)
gp = -hbar**2/(2*m)*sp.diff(s, x, 2) + g*(s**2 - n)*s
assert sp.simplify(gp.rewrite(sp.exp)) == 0
dens = hbar**2/(2*m)*sp.diff(s, x)**2 + g*(s**2 - n)**2/2
assert sp.simplify(dens - g*n**2*(1 - sp.tanh(x/xi)**2)**2) == 0
Es = g*n**2*xi*sp.integrate((1 - y**2), (y, -1, 1))
assert sp.simplify(Es - sp.Rational(4, 3)*hbar*n*sp.sqrt(g*n/m)) == 0
# vortex ring barrier with the logarithm held fixed: E = a R, p = c R^2
a, c, v, R = sp.symbols("a c v R", positive=True)
F = a*R - v*c*R**2
Rs = sp.solve(sp.diff(F, R), R)[0]
assert sp.simplify(F.subs(R, Rs) - a**2/(4*c*v)) == 0
# relativistic flow: v_i = c^2 d_i theta / (-d_t theta); circulation of v is not stepped
vals = []
for av in (sp.Rational(1, 2), sp.Integer(1)):
    val = sp.N(sp.Integral(1/(2 + av*sp.cos(x)), (x, 0, 2*sp.pi)), 30)
    assert abs(val - sp.N(2*sp.pi/sp.sqrt(4 - av**2), 30)) < 1e-20
    vals.append(val)
assert circ(1) == unit and vals[0] != vals[1]
print("PASS F03")

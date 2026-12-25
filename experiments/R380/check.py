"""Exact controls for fixed-law inversion. The universal lower bound is topological."""
import sympy as sp

metric = sp.diag(-1, 1, 1, 1)
time = sp.eye(4)[:, 0]
axes = [sp.eye(4)[:, i] for i in range(1, 4)]
h = sp.Rational(3, 5)
bulk = sp.Rational(5, 4)
probes = [time] + [bulk*(time+h*d) for d in (axes[0], -axes[0], axes[1], axes[2])]
for u in probes:
    assert (u.T*metric*u)[0] == -1
assert probes[1]+probes[2] == 2*bulk*time
assert sp.Matrix.hstack(*probes).rank() == 4
ray = probes[1]
arguments = [-(u.T*metric*ray)[0] for u in probes]
assert arguments == list(map(sp.Rational, ["5/4", 1, "17/8", "25/16", "25/16"]))
readings = [3-1/z**2 for z in arguments]
assert readings == list(map(sp.Rational, ["59/25", 2, "803/289", "1619/625", "1619/625"]))
assert [1/sp.sqrt(3-y) for y in readings] == arguments
components = [(arguments[0]-arguments[i]/bulk)/h for i in (1, 3, 4)]
assert sp.Matrix([arguments[0], *components]) == ray
G, C, a, X, t, Y0, Y1 = sp.symbols("G C a X t Y0 Y1", positive=True)
Y = G*(C-a/X**2)
assert sp.simplify(sp.sqrt(a*G/(C*G-Y))-X) == 0
assert sp.simplify(sp.diff(Y, X) - 2*G*a/X**3) == 0
ratio = sp.sqrt((C*G-Y0)/(C*G-Y1))
assert sp.simplify(sp.diff(ratio, G)/ratio - C*(1-ratio**2)/(2*(C*G-Y0))) == 0
d = sp.symbols("d", real=True)
term = (1+d*t)**(-sp.Rational(1, 2))
assert sp.simplify(sp.diff(term, t, 2) - 3*d**2/(4*(1+d*t)**sp.Rational(5, 2))) == 0
assert sp.limit(C-a/X**2, X, sp.oo) == C
hidden = [bulk*(time + sign*h*axes[2]) for sign in (-1, 1)]
for direction in (axes[0], -axes[0], axes[1], -axes[1]):
    assert ((time+h*direction).T*metric*(hidden[1]-hidden[0]))[0] == 0
print("R380 fixed gain, signed reconstruction, derivative, convexity and coplanar ambiguity PASS")

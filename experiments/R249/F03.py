"""R249 F03 exact checks: patches, holonomy, field angular momentum."""
import sympy as sp

r, th, ph = sp.symbols("r theta phi", positive=True)
g, q, hbar = sp.symbols("g q hbar", positive=True)
AN = g * (1 - sp.cos(th)) / (4 * sp.pi * r * sp.sin(th))     # phi component
AS = -g * (1 + sp.cos(th)) / (4 * sp.pi * r * sp.sin(th))
for Aph in (AN, AS):
    Br = sp.diff(sp.sin(th) * Aph, th) / (r * sp.sin(th))
    Bth = -sp.diff(r * Aph, r) / r
    assert sp.simplify(Br - g / (4 * sp.pi * r ** 2)) == 0 and sp.simplify(Bth) == 0
grad_phi = sp.diff(g * ph / (2 * sp.pi), ph) / (r * sp.sin(th))
assert sp.simplify(AN - AS - grad_phi) == 0
# Holonomy of the latitude circle; as theta -> pi the circle shrinks to a point.
flux = sp.simplify(2 * sp.pi * r * sp.sin(th) * AN)
assert sp.simplify(flux - g * (1 - sp.cos(th)) / 2) == 0
end = sp.exp(sp.I * q * flux.subs(th, sp.pi) / hbar)
n = sp.symbols("n", integer=True)
assert sp.simplify(end.subs(q, 2 * sp.pi * hbar * n / g)) == 1
assert sp.simplify(end.subs(q, sp.pi * hbar / g) + 1) == 0          # negative control
# Field angular momentum: r x (E x B) = -(q/4 pi) (B.grad) rhat for every B.
X = sp.Matrix(sp.symbols("x y z", real=True))
B = sp.Matrix(sp.symbols("B1 B2 B3"))
R = sp.sqrt(X.dot(X))
E = q * X / (4 * sp.pi * R ** 3)
lhs = X.cross(E.cross(B))
rhs = -q / (4 * sp.pi) * (X / R).jacobian(X) * B
assert all(sp.simplify(v) == 0 for v in lhs - rhs)
# Surface term at infinity: the angular average of rhat vanishes.
rhat = [sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)]
for c in rhat:
    assert sp.integrate(sp.integrate(c * sp.sin(th), (ph, 0, 2 * sp.pi)), (th, 0, sp.pi)) == 0
# Dyons: cross terms give (q1 g2 - q2 g1); equal ratios cancel.
q1, q2, g1, g2, k, al = sp.symbols("q1 q2 g1 g2 k alpha")
J = q1 * g2 - q2 * g1
assert J.subs({g1: k * q1, g2: k * q2}) == 0
# Irrational electric parts allowed for dyons of one magnetic charge.
e = sp.symbols("e", positive=True)
gm = 2 * sp.pi * hbar / e
m, mm = sp.symbols("m mm", integer=True)
d1, d2 = e * (al + m), e * (al + mm)
assert sp.simplify((d1 * gm - d2 * gm) / (2 * sp.pi * hbar) - (m - mm)) == 0
assert sp.simplify(e * gm / (2 * sp.pi * hbar)) == 1
print("F03 ok")

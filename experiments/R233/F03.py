"""R233/F03 exact checks: inequivalent Lagrangians."""
import sympy as sp

t, m, om, hb, gam = sp.symbols('t m omega hbar gamma', positive=True)
x1, x2 = sp.Function('x1')(t), sp.Function('x2')(t)
v1, v2 = x1.diff(t), x2.diff(t)
L1 = m*(v1**2 + v2**2)/2 - m*om**2*(x1**2 + x2**2)/2
L2 = m*v1*v2 - m*om**2*x1*x2
E = lambda L, q: sp.expand(L.diff(q.diff(t)).diff(t) - L.diff(q))
assert sp.expand(E(L1, x1) - E(L2, x2)) == 0 and sp.expand(E(L1, x2) - E(L2, x1)) == 0
c = sp.symbols('c')
assert sp.expand(E(L1, x1) - c*E(L2, x1)).coeff(x1.diff(t, 2)) == m     # no c removes it
H = lambda L: sum(q.diff(t)*L.diff(q.diff(t)) for q in (x1, x2)) - L
assert sp.expand(H(L2) - (m*v1*v2 + m*om**2*x1*x2)) == 0
assert sp.expand(H(L2) - H(L1)) != 0
# same charge from different symmetries
J1 = L1.diff(v1)*(-x2) + L1.diff(v2)*x1
J2 = L2.diff(v1)*x1 + L2.diff(v2)*(-x2)
assert sp.expand(J1 - m*(x1*v2 - x2*v1)) == 0 and sp.expand(J2 - J1) == 0

# H2 spectrum on Hermite functions (units m = omega = hbar = 1)
a, b = sp.symbols('a b', real=True)
psi = lambda n, z: sp.hermite(n, z)*sp.exp(-z**2/2)
for n, k in [(0, 0), (0, 3), (2, 1), (4, 4)]:
    F = psi(n, (a + b)/sp.sqrt(2))*psi(k, (a - b)/sp.sqrt(2))
    HF = -F.diff(a, b) + a*b*F
    assert sp.simplify((HF - (n - k)*F)/sp.exp(-(a**2 + b**2)/2)) == 0

# free motion: any regular F(v)
F = sp.Function('F')
q = sp.Function('q')(t)
Lf = F(q.diff(t))
eq = Lf.diff(q.diff(t)).diff(t)
assert sp.simplify(eq/q.diff(t, 2)).has(F) and not sp.simplify(eq/q.diff(t, 2)).has(q.diff(t, 2))

# friction: two energies
v = q.diff(t)
La = sp.exp(gam*t)*v**2/2
Lb = v*sp.log(v) - gam*q
on = {q.diff(t, 2): -gam*v}
Ha = v*La.diff(v) - La
Hb = v*Lb.diff(v) - Lb
assert sp.simplify(Hb - (v + gam*q)) == 0
assert sp.simplify(Hb.diff(t).subs(on)) == 0 and sp.simplify(Ha.diff(t).subs(on)) != 0
print('PASS R233/F03')

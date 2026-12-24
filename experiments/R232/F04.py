"""R232/F04 exact checks: converse identity, Runge-Lenz, inequivalent actions."""
import sympy as sp

t, k = sp.symbols('t k')
q = [sp.Function(n)(t) for n in ('x', 'y', 'z')]
v = [f.diff(t) for f in q]
r = sp.sqrt(sum(f**2 for f in q))
L = sum(u**2 for u in v)/2 + k/r
xv = sum(a*b for a, b in zip(q, v))
v2 = sum(u**2 for u in v)
Q = q[0]*v2 - v[0]*xv - k*q[0]/r          # A.n with n along x
n = (1, 0, 0)
xi = [2*q[0]*v[i] - v[0]*q[i] - xv*n[i] for i in range(3)]
# W = 1, so xi = dQ/dv.
V = sp.symbols('V0:3')
Qs = Q.subs(dict(zip(v, V)))
for i in range(3):
    assert sp.simplify(Qs.diff(V[i]).subs(dict(zip(V, v))) - xi[i]) == 0
# Off-shell identity delta L = d(p.xi - Q)/dt.
dL = sum(sp.diff(L.subs(dict(zip(v, V))), q[i]).subs(dict(zip(V, v)))*xi[i] + v[i]*xi[i].diff(t)
         for i in range(3))
assert sp.simplify(dL - (sum(v[i]*xi[i] for i in range(3)) - Q).diff(t)) == 0
# Conserved on shell.
on = {q[i].diff(t, 2): -k*q[i]/r**3 for i in range(3)}
assert sp.simplify(Q.diff(t).subs(on)) == 0
# Not a point symmetry: velocity coefficient is not proportional to the identity.
M = sp.Matrix([[xi[i].diff(v[j]) for j in range(3)] for i in range(3)])
assert M[1, 0] != 0 or M[0, 1] != 0

# Two actions for the oscillator.
x, y = q[0], q[1]
L1 = (v[0]**2 + v[1]**2 - x**2 - y**2)/2
L2 = v[0]*v[1] - x*y
def el(L, f):
    return (sp.diff(L, f.diff(t)).diff(t) - sp.diff(L, f)).doit()
assert el(L1, x) == el(L2, y) and el(L1, y) == el(L2, x)
H1 = (v[0]**2 + v[1]**2 + x**2 + y**2)/2
H2 = v[0]*v[1] + x*y
osc = {x.diff(t, 2): -x, y.diff(t, 2): -y}
assert sp.simplify(H1.diff(t).subs(osc)) == 0 and sp.simplify(H2.diff(t).subs(osc)) == 0
a, b, c, d = sp.symbols('a b c d')
J = sp.Matrix([(a*a + b*b + c*c + d*d)/2, a*b + c*d]).jacobian([a, b, c, d])
assert J.subs({a: 1, b: 2, c: 3, d: 5}).rank() == 2      # functionally independent
# Negative control: a non-conserved Q fails the on-shell test.
assert sp.simplify((v[0]*v[0]).diff(t).subs(osc)) != 0
print('PASS R232 F04')

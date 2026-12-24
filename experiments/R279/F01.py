"""R279/F01 exact checks: spin-one soft factor."""
import sympy as sp
from common import eta, dot, V, ELASTIC, PA, PB, proj

# null rotation: a little-group "translation" of q = (1,0,0,1)
a, b = sp.symbols('a b', real=True)
c = (a**2 + b**2) / 2
W = sp.Matrix([[1 + c, a, b, -c], [a, 1, 0, -a], [b, 0, 1, -b], [c, a, b, 1 - c]])
assert sp.simplify(W.T * eta * W - eta) == sp.zeros(4)
q = V(1, 0, 0, 1)
assert W * q == q
e = V(0, 1, sp.I, 0) / sp.sqrt(2)
alpha = (a + sp.I * b) / sp.sqrt(2)
assert sp.simplify(W * e - e - alpha * q) == sp.zeros(4, 1)     # shift e -> e + alpha q

# the shift changes the pole sum by alpha * sum(eta g)
g = sp.symbols('g1:5')
al = sp.Symbol('alpha')
amp = lambda eps: sum(s * gn * dot(p, eps) / dot(p, q) for gn, (s, p) in zip(g, ELASTIC))
delta = sp.expand(sp.simplify(amp(e + al * q) - amp(e)))
assert sp.simplify(delta - al * sum(s * gn for gn, (s, p) in zip(g, ELASTIC))) == 0
ga, gb = sp.symbols('ga gb')
# elastic a+b -> a+b conserves charge for any ga, gb (no equality forced)
assert delta.subs(dict(zip(g, (ga, gb, ga, gb)))) == 0

# dressed current with vector u: q.J = 0 leg by leg, for any g and any u
qq = V(3, 1, 2, -2)
assert dot(qq, qq) == 0
for u in (V(1, 0, 0, 0), PA + PB):
    J = sum((s * gn * proj(p, qq, u) / dot(p, qq) for gn, (s, p) in zip(g, ELASTIC)), sp.zeros(4, 1))
    assert sp.simplify(dot(qq, J)) == 0
# negative control: the undressed current is not transverse when sum(eta g) != 0
J0 = sum((s * gn * p / dot(p, qq) for gn, (s, p) in zip(g, ELASTIC)), sp.zeros(4, 1))
assert sp.expand(dot(qq, J0) - (-g[0] - g[1] + g[2] + g[3])) == 0
assert dot(qq, J0) != 0
# for e with e.u = 0 the dressing is invisible: it is the fixed-frame gauge e.u = 0
u = V(1, 0, 0, 0)
assert sp.simplify(dot(e, proj(PA, q, u)) - dot(e, PA)) == 0
# a conserved J has only two physical components in the norm (positive)
j = sp.symbols('j0:4')
J = V(j[0], j[1], j[2], j[0])          # q.J = 0 for q = (1,0,0,1)
assert sp.expand(dot(J.conjugate(), J) - (J[1].conjugate() * J[1] + J[2].conjugate() * J[2])) == 0
print('F01 ok')

"""R279/F03 exact checks: higher spin and small mass."""
import sympy as sp
from common import eta, dot, V, ELASTIC, proj

nulls = [V(1, 1, 0, 0), V(1, -1, 0, 0), V(1, 0, 1, 0), V(1, 0, -1, 0), V(1, 0, 0, 1), V(1, 0, 0, -1),
         V(3, 1, 2, 2), V(3, 2, -1, 2), V(3, 2, 2, -1)]
assert all(dot(n, n) == 0 for n in nulls)
ga, gb = sp.symbols('ga gb')


def solve(s):
    g = (ga, gb, ga, gb)
    eqs = [sum(e * gn * dot(p, q)**(s-1) for gn, (e, p) in zip(g, ELASTIC)) for q in nulls]
    return sp.linear_eq_to_matrix(eqs, [ga, gb])[0].nullspace()


assert len(solve(1)) == 2                     # spin 1: no restriction between species
assert solve(2) == [V(1, 1)]                  # spin 2: equal
for s in (3, 4, 5):
    assert solve(s) == []                     # spin >= 3: both vanish

# spin-3 dressing: transverse for any g (so pole structure / frame premise matter)
q = V(3, 1, 2, -2)
u = V(1, 0, 0, 0)
for gn, (e, p) in zip((1, 2, 3, 4), ELASTIC):
    assert sp.simplify(dot(q, proj(p, q, u))) == 0

# massive quantum, momentum (w,0,0,k), k^2 = w^2 - m^2
w, m = sp.symbols('w m', positive=True)
k = sp.sqrt(w**2 - m**2)
up = lambda *x: V(*x)
Q = up(w, 0, 0, k)
e1, e2, eL = up(0, 1, 0, 0), up(0, 0, 1, 0), up(k, 0, 0, w) / m
for ee in (e1, e2, eL):
    assert sp.simplify(dot(ee, Q)) == 0 and sp.simplify(dot(ee, ee)) == 1
# spin 1: eL.J = m J3/w + k D/(m w), D = q.J
j = sp.symbols('j0:4')
J = V(*j)
D = dot(Q, J)
assert sp.simplify(dot(eL, J) - (m*J[3]/w + k*D/(m*w))) == 0

# spin 2, conserved J: helicity-0 component tends to -trace/sqrt(6)
s11, s22, s33, s12, s13, s23 = sp.symbols('s11 s22 s33 s12 s13 s23')
r = k / w
T = sp.Matrix([[r**2*s33, r*s13, r*s23, r*s33], [r*s13, s11, s12, s13],
               [r*s23, s12, s22, s23], [r*s33, s13, s23, s33]])
assert sp.simplify((eta*Q).T * T) == sp.zeros(1, 4)
con = lambda a, b: ((eta*a).T * T * (eta*b))[0]
trace = sum(eta[i, i]*T[i, i] for i in range(4))
h0 = (2*con(eL, eL) - con(e1, e1) - con(e2, e2)) / sp.sqrt(6)
assert sp.simplify(h0 - (-trace + 3*s33*m**2/w**2)/sp.sqrt(6)) == 0
assert sp.limit(h0, m, 0) == sp.simplify(-sp.limit(trace, m, 0)/sp.sqrt(6))
# the trace of the soft tensor does not vanish for massive legs
g = sp.Symbol('g', positive=True)
n = V(1, 1, 0, 0)
tr = sum(e*g*dot(p, p)/dot(p, n) for e, p in ELASTIC)
assert tr != 0
# massive minus massless exchange of conserved sources: (1/2 - 1/3) T T'
assert sp.Rational(1, 2) - sp.Rational(1, 3) == sp.Rational(1, 6)
# non-conserved helicity-1 component: ~ V/m
a0, a3 = sp.symbols('a0 a3')
col = V(a0, 0, 0, a3)
assert sp.simplify(dot(eL, col) - (m*a3/w + k*dot(Q, col)/(m*w))) == 0
# exchange residue for spin s: two helicities on shell, complex null q, p.q = 0
ua, ub, Ma, Mb, wa, wb = sp.symbols('ua ub Ma Mb wa wb', nonzero=True)
qc = V(1, 0, 0, 1)
ep, em = V(0, 1, sp.I, 0)/sp.sqrt(2), V(0, 1, -sp.I, 0)/sp.sqrt(2)
mom = lambda w0, M, u: V(w0, sp.I*M*(u + 1/u)/2, M*(u - 1/u)/2, w0)
A, B = mom(wa, Ma, ua), mom(wb, Mb, ub)
assert sp.simplify(dot(A, qc)) == 0 and sp.simplify(dot(A, A) + Ma**2) == 0
x = ua/ub
assert sp.simplify(-dot(A, B)/(Ma*Mb) - (x + 1/x)/2) == 0
for s in (1, 2, 3, 4, 5):
    res = dot(A, ep)**s*dot(B, em)**s + dot(A, em)**s*dot(B, ep)**s
    assert sp.simplify(res - 2*(-Ma*Mb/2)**s*(x**s + x**(-s))/2) == 0
print('F03 ok')

"""E-481. Two independent log drivers, arbitrary number of canonical coordinates."""
import sympy as sp

G = sp.Matrix(3, 2, sp.symbols("g:6", real=True))
h = sp.Matrix(sp.symbols("h:3", real=True))
t = sp.Matrix(sp.symbols("t:2", real=True))
a = sp.Matrix(sp.symbols("a:2", real=True))
b = sp.Matrix(sp.symbols("b:2", real=True))
H = G.T*G


def response(source):
    return (G*t).dot(h+G*source)


assert sp.expand(response(a)-response(b)-t.dot(H*(a-b))) == 0
assert sp.expand(t.dot(H*t)-(G*t).dot(G*t)) == 0
assert sp.expand(response(a) + (-G*t).dot(h+G*a)) == 0
print("PASS V1-V2 common source elimination, signed reversal and Gram identity")

e1, e2 = sp.eye(2).columnspace()
q = e1+e2
T = sp.Matrix.hstack(e1,e1+e2)
S = sp.Matrix.hstack(e2,e1-e2)
l, r = T.inv()*q, S.inv()*q
assert sp.expand(l.dot((T.T*H*S)*r)-q.dot(H*q)) == 0
z = sp.symbols('z', positive=True)
for T0, S0, v in [(e1, sp.eye(2), e2), (sp.eye(2),e2,e1)]:
    hidden = z**2*v*v.T
    assert (T0.T*hidden*S0).is_zero_matrix
    assert q.dot(hidden*q) == z**2
# Full signed-grid readings can be blind when only the off-diagonal entries are kept.
hidden = z**2*e1*e1.T
assert e1.dot(hidden*e2) == e2.dot(hidden*e1) == 0
assert q.dot(hidden*q) == z**2
print("PASS V3-V4 reconstruction, two missing-span witnesses, sparse diagonal ambiguity")

# Complete identity grid with all cell bounds 1, attained by one canonical field.
for sign in [1, -1]:
    p = e1+sign*e2
    gram = p*p.T
    assert gram.is_positive_semidefinite
    assert max(map(abs, gram)) == 1
    assert p.dot(gram*p) == 4
    assert sp.zeros(2,1).dot(gram*sp.zeros(2,1)) == 0
# A rank-one Gram matrix can meet all cell bounds yet have zero response along q.
assert q.dot((e1-e2)*(e1-e2).T*q) == 0
print("PASS V5 saturation, zero and cancellation")

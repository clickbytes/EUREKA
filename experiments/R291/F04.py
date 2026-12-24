"""R291/F04 exact checks: countermodels for TNS, ENT, CRT."""
from sympy import Matrix, sqrt, Rational, zeros, eye, simplify, kronecker_product as T

v = lambda *x: Matrix(x)
e0, e1 = v(1, 0), v(0, 1)
p, m = v(1, 1)/sqrt(2), v(1, -1)/sqrt(2)
proj = lambda s: s*s.H

# direct sum: copying is a linear isometry
C = Matrix.vstack(eye(2), eye(2))/sqrt(2)
assert C.H*C == eye(2)
for s in (e0, e1, p):
    assert simplify(C*s - Matrix.vstack(s, s)/sqrt(2)) == zeros(4, 1)

# product states only: Alice's basis does not change Bob's average output
beta = [e0, p]; alpha = [p, e0]; w = [Rational(1, 3), Rational(2, 3)]
def bob(basis):
    tot = zeros(4)
    for a in basis:
        for wi, al, be in zip(w, alpha, beta):
            tot += wi*abs((a.H*al)[0])**2*proj(T(be, be))
    return simplify(tot)
assert bob((e0, e1)) == bob((p, m))
# negative control: with the entangled pair it does change
def ent(basis):
    return simplify(sum((proj(T(s, s)) for s in basis), zeros(4))/2)
assert ent((e0, e1)) != ent((p, m))

# uniform rule: keeps NOS and the joint rule, breaks certainty
born = lambda s, basis: [simplify(abs((b.H*s)[0])**2) for b in basis]
uniform = lambda s, basis: [Rational(1, len(basis))]*len(basis)
def bob_marginal(rule, alice):
    phi = (T(e0, e0)+T(e1, e1))/sqrt(2)
    joint = rule(phi, [T(a, y) for a in alice for y in (e0, e1)])
    return [simplify(joint[0]+joint[2]), simplify(joint[1]+joint[3])]
for rule in (born, uniform):
    assert bob_marginal(rule, (e0, e1)) == bob_marginal(rule, (p, m))
assert born(p, (p, m))[0] == 1 and uniform(p, (p, m))[0] != 1
# a reversible two-part operation makes the entangled pair from a product state
H1 = Matrix([[1, 1], [1, -1]])/sqrt(2)
cnot = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
U = cnot*T(H1, eye(2))
assert U.H*U == eye(4) and simplify(U*T(e0, e0) - (T(e0, e0)+T(e1, e1))/sqrt(2)) == zeros(4, 1)

print("F04 PASS")

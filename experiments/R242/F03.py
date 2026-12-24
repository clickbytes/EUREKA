"""R242/F03: exact checks of the correlation balance."""
from itertools import product
from sympy import Rational as R, Symbol, factorint, expand, Matrix, sqrt, simplify, N

def ln(q):
    q = R(q)
    return (sum(e * Symbol(f"L{p}") for p, e in factorint(q.p).items())
            - sum(e * Symbol(f"L{p}") for p, e in factorint(q.q).items()))

def H(ps):
    return expand(-sum(p * ln(p) for p in ps if p))

def D(p, q):
    return expand(sum(a * (ln(a) - ln(b)) for a, b in zip(p, q) if a))

def bern(p):
    return [1 - p, p]

a, b = R(1, 5), R(1, 3)          # cold, hot excitation
states = list(product((0, 1), repeat=3))                    # (s,h,c)
P0 = {(s, h, c): (bern(a)[c] * bern(b)[h] if s == c else 0) for s, h, c in states}
def U(x):                                                   # controlled swap
    s, h, c = x
    return (s, c, h) if s == 1 else x
assert sorted(map(U, states)) == states                     # measure preserving
assert all(U(x)[1] + U(x)[2] == x[1] + x[2] for x in states)  # no work
P1 = {U(x): v for x, v in P0.items()}
def marg(P, i):
    return [sum(v for x, v in P.items() if x[i] == k) for k in (0, 1)]
assert marg(P0, 0) == marg(P1, 0) == bern(a)                # engine returns
assert marg(P0, 1) == bern(b) and marg(P0, 2) == bern(a)    # canonical marginals
q = marg(P1, 1)[1] - b
assert q == a * (1 - b) == R(2, 15) and marg(P1, 2)[1] == a - q
def corr(P):
    return expand(sum(H(marg(P, i)) for i in range(3)) - H(list(P.values())))
lhs = q * ln((1 - a) / a) - q * ln((1 - b) / b)             # sum beta_i Q_i /eps
rhs = corr(P0) - corr(P1) - D(marg(P1, 1), bern(b)) - D(marg(P1, 2), bern(a))
assert expand(lhs - rhs) == 0
assert N(lhs.subs({Symbol(f"L{p}"): __import__("sympy").log(p) for p in (2, 3, 5, 7)})) > 0
assert expand(corr(P0) - H(bern(a))) == 0                   # cost of the record
assert expand(lhs - (rhs - corr(P0))) != 0                  # negative control

# two qubits, coherent correlation, basis |hc>: 00,01,10,11
p = [(1 - b) * (1 - a), (1 - b) * a, b * (1 - a), b * a]
chi = R(2, 15)
rho = Matrix.diag(*p)
rho[1, 2] = rho[2, 1] = chi
assert chi ** 2 <= p[1] * p[2]                              # positive state
cs, sn = R(4, 5), R(3, 5)
def rot(sign):
    return Matrix([[1, 0, 0, 0], [0, cs, -sign * sn, 0], [0, sign * sn, cs, 0], [0, 0, 0, 1]])
def hot_gain(r0, sign):
    r1 = rot(sign) * r0 * rot(sign).T
    assert r1[1, 1] + r1[2, 2] == r0[1, 1] + r0[2, 2]
    return (r1[2, 2] + r1[3, 3]) - (r0[2, 2] + r0[3, 3])
assert hot_gain(rho, 1) == R(2, 25)                         # hot gains: cold to hot
assert hot_gain(Matrix.diag(*p), 1) == -R(6, 125)           # without chi: hot to cold
assert hot_gain(rho, -1) < 0                                # wrong phase: no reversal
print("PASS F03")

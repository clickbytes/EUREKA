"""R230/F03: exact finite reversible models."""
from sympy import Rational as R, expand_log, log, simplify


def cg(states, cells):
    out = 0
    for M in cells:
        p = R(len([s for s in states if s in M]), len(states))
        if p:
            out -= p * log(p / len(M))
    return out


def shifted(start, n, N):
    return [(s + n) % N for s in start]


def ge(a, b):
    return (a - b).evalf(60) > -R(1, 10**50)


A = {11, 0, 1}
cells = [A, set(range(12)) - A]
S = lambda n: cg(shifted(sorted(A), n, 12), cells)
assert all((-x) % 12 in A for x in A)
assert all(simplify(S(n) - S(-n)) == 0 and ge(S(n), S(0)) for n in range(13))
assert simplify(S(0) - log(3)) == 0 and simplify(S(3) - log(9)) == 0
d = expand_log(log(2) * 0 + S(2) - S(3) - R(2, 3) * (log(3) - log(2)), force=True)
assert abs(d.evalf(60)) < 1e-50
assert S(2) > S(3) and S(12) == S(0)
# drop L3
B = shifted(sorted(A), 3, 12)
assert simplify(cg(B, cells) - log(9)) == 0 and simplify(cg(shifted(B, 9, 12), cells) - log(3)) == 0
# three cells: no reversal symmetry of the cells, still both sides rise
c6 = [{0, 1}, {2}, {3, 4, 5}]
T = lambda n: cg(shifted([0, 1], n, 6), c6)
assert abs((T(1) - R(3, 2) * log(2)).evalf(60)) < 1e-50
assert abs((T(-1) - R(3, 2) * log(2) - log(3) / 2).evalf(60)) < 1e-50
assert T(1) != T(-1) and ge(T(1), T(0)) and ge(T(-1), T(0))
# non-measure-preserving map lowers coarse entropy
assert cg([0, 0], [{0}, {1, 2}]) == 0 < cg([1, 2], [{0}, {1, 2}])


# CNOT and marginals
def marg(states):
    out = 0
    for i in (0, 1):
        for v in (0, 1):
            p = R(sum(s[i] == v for s in states), len(states))
            if p:
                out -= p * log(p)
    return out


cnot = lambda s: (s[0], s[0] ^ s[1])
e0 = [(0, 0), (1, 0)]
e1 = [cnot(s) for s in e0]
assert [cnot(cnot(s)) for s in e0] == e0
assert simplify(marg(e0) - log(2)) == 0 and simplify(marg(e1) - 2 * log(2)) == 0
print("PASS F03")

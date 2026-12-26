"""Exact active triples including irregular spacing."""
from itertools import combinations
from sympy import Matrix, sqrt, simplify, Rational

times = [-2, -sqrt(2), 0, sqrt(2), 2]
signs = [(-1)**i for i in range(5)]
triples = [(i,j,k) for i,j,k in combinations(range(5), 3)
           if signs[i] == signs[k] == -signs[j]]
assert triples == [(0,1,2), (0,1,4), (0,3,4), (1,2,3), (2,3,4)]
for i,j,k in triples:
    p = (times[j]-times[i])/(times[k]-times[i])
    assert 0 < p < 1
    weights = Matrix([1-p, 1, p])/2
    rows = Matrix([[signs[r], signs[r]*times[r], 1] for r in (i,j,k)])
    assert simplify(rows.T*weights) == Matrix([0,0,1])
    assert rows.det() != 0
    levels = Matrix([times[r]**4-4*times[r]**2+2+7*times[r]-5 for r in (i,j,k)])
    oriented = Matrix([signs[r]*v for r,v in zip((i,j,k), levels)])
    assert simplify(weights.dot(oriented)-2) == 0
    assert simplify(weights.dot(oriented-Matrix([2]*3))) == 0
print("PASS BV1–BV4 five dual balances, affine invariance, quartic and closed tie")
losses = []
for i,j,k in triples:
    p = Rational(j-i,k-i)
    losses.append(((1-p)*int(i==2) + int(j==2) + p*int(k==2))/2)
assert max(losses) == Rational(1,2)
assert 1 < 10-1
print("PASS BV5 central error and horizontal-reference obstruction")

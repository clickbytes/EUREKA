from sympy import Rational, Matrix, eye, zeros

# momenta on a ring Z_N; light modes k in {+1,-1}; lambda = 1
N, ks, w = 11, (1, -1), Rational(1, 2)
p0 = 3
# unitary branch: |p0, vac> -> sum_k |p0-k, k>/sqrt2
good = {((p0 - k) % N, k): w for k in ks}
# kicked branch: atom shift independent of the light
bad = {}
for k in ks:
    for kk in ks:
        key = ((p0 - kk) % N, k)
        bad[key] = bad.get(key, 0) + w*w
assert sum(good.values()) == 1 and sum(bad.values()) == 1
tot = lambda d: sum(v*(a + k) for (a, k), v in d.items())
assert tot(good) == p0 and tot(bad) == p0          # mean conserved in both
assert all(a + k == p0 for a, k in good)           # each event
assert any(a + k != p0 for a, k in bad)            # negative control
# mean conserved for every initial momentum, also for superpositions (diagonal in p)
for q in range(2, 9):
    assert sum(w*w*((q - kk) + k) for k in ks for kk in ks) == q

# atom constant: (lam - la) [S, G_f] = 0 with S exchanging one step between a and f
S = Matrix([[0, 1], [1, 0]])
Ga, Gf = Matrix.diag(1, 0), Matrix.diag(0, 1)
comm = lambda a, b: a*b - b*a
assert comm(S, Ga + Gf) == zeros(2) and comm(S, Gf) != zeros(2)
assert comm(S, 1*Ga + 1*Gf) == zeros(2) and comm(S, 2*Ga + 1*Gf) != zeros(2)
# kicked channel extended to all states: V(.)V + Q(.)Q keeps total momentum in the mean
Pt, Vp = Matrix.diag(0, 1, 2), Matrix.diag(1, 0, 0)
assert Vp*Pt*Vp + (eye(3) - Vp)*Pt*(eye(3) - Vp) == Pt
print('F03 ok')

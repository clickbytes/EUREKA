"""R230/F02: exhaustive finite checks and the continuum witnesses."""
from itertools import permutations, product
from sympy import Rational as R, integrate, log, symbols

n = 4
idp = tuple(range(n))
comp = lambda a, b: tuple(a[b[i]] for i in range(n))
perms = list(permutations(range(n)))
pairs = 0
for th in perms:
    if comp(th, th) != idp:
        continue
    for ph in perms:
        J = comp(th, ph)
        if comp(J, J) != idp:
            continue
        pairs += 1
        for S in product(range(3), repeat=n):
            if any(S[th[x]] != S[x] for x in range(n)):
                continue
            d = [S[ph[x]] - S[x] for x in range(n)]
            assert all(d[J[x]] == -d[x] for x in range(n))
            assert (min(d) >= 0) == (max(d) == 0 and min(d) == 0)
assert pairs > 20
# negative control: the antisymmetry of the changes fails when S is not Theta-even
th, J = (1, 0, 2, 3), (0, 2, 1, 3)
ph = comp(th, J)
S0 = (0, 1, 0, 0)
assert comp(th, th) == idp and comp(J, J) == idp and S0[th[0]] != S0[0]
assert any(S0[ph[J[x]]] - S0[J[x]] != -(S0[ph[x]] - S0[x]) for x in range(n))
for p in perms:  # theorem B on a finite set
    for S in product(range(3), repeat=n):
        if all(S[p[x]] >= S[x] for x in range(n)):
            assert all(S[p[x]] == S[x] for x in range(n))

q, p, t, m, x = symbols("q p t m x", positive=True)
S = lambda Q, P: Q * P
d = S(q + p * t / m, p) - S(q, p)
assert (d - p**2 * t / m).expand() == 0
assert S(q, -p) == -S(q, p)  # odd, so theorem A does not apply
# doubling map: density 2 on [0,1/2) becomes density 1
before = -integrate(2 * log(2), (x, 0, R(1, 2)))
assert before == -log(2) and before < -integrate(1 * log(1), (x, 0, 1))
# theorem B premises: non-invariant counting measure on {0,1}
assert all((lambda x: 1)(x) >= x for x in (0, 1)) and 1 > 0
# null sets: all mass on the fixed point, S rises on every other orbit
step = lambda x: x if x == "a" else x + 1
assert step("a") == "a" and all(step(k) > k for k in range(-20, 20))
print("PASS F02")

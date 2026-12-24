"""F01: exact factorial-moment identity and countermodels."""
from fractions import Fraction as Fr
from itertools import combinations, permutations
from math import factorial, comb

def falling(N, a):
    out = 1
    for n, k in zip(N, a):
        for j in range(k):
            out *= n - j
    return out

def closure(start, al, be):
    seen, todo = {start}, [start]
    while todo:
        N = todo.pop()
        for u, v in ((al, be), (be, al)):
            if all(n >= k for n, k in zip(N, u)):
                M = tuple(n - a + b for n, a, b in zip(N, u, v))
                if M not in seen:
                    seen.add(M); todo.append(M)
    return sorted(seen)

def weight(N, z, extra=lambda N: 1):
    w = Fr(1)
    for n, x in zip(N, z):
        w *= x**n / factorial(n)
    return w * extra(N)

def mean(S, z, f, extra=lambda N: 1):
    return sum(weight(N, z, extra) * f(N) for N in S) / sum(weight(N, z, extra) for N in S)

cases = [((1, 1, 0), (0, 0, 1), (5, 7, 0)), ((2, 0), (0, 1), (9, 0)),
         ((1, 2, 0), (0, 0, 2), (4, 8, 1)), ((1, 0, 1), (0, 1, 1), (6, 0, 2))]
for al, be, start in cases:
    z = [Fr(3, 2), Fr(5, 7), Fr(11, 3)][:len(al)]
    S = closure(start, al, be)
    znu = Fr(1)
    for x, a, b in zip(z, al, be):
        znu *= x**(b - a)
    assert mean(S, z, lambda N: falling(N, be)) == znu * mean(S, z, lambda N: falling(N, al))

# concentration form fails for one A and one B
for r in (Fr(1, 3), Fr(2), Fr(7, 5)):
    z, S = [Fr(1), Fr(1), r], closure((1, 1, 0), (1, 1, 0), (0, 0, 1))
    A, B, C = (mean(S, z, lambda N, i=i: N[i]) for i in range(3))
    assert C / (A * B) == r * (1 + r) != r

# labelled atoms give the factorials
for a in range(1, 5):
    for b in range(1, 5):
        for k in range(min(a, b) + 1):
            ways = sum(1 for s in combinations(range(a), k) for _ in permutations(range(b), k))
            assert ways == Fr(factorial(a) * factorial(b), factorial(a-k) * factorial(b-k) * factorial(k))

# ratio bounds used for the large-number limit
al, be, V = (1, 1, 0), (0, 0, 2), 40
S = closure((40, 60, 0), al, be)
z = [Fr(V * 1), Fr(V * 1), Fr(V * 1)]
K = Fr(1)  # z^nu = V^0
S = sorted(S, key=lambda N: N[2])
def h(N):
    c = [Fr(n, V) for n in N]
    return None if c[2] == 0 else K * c[0] * c[1] / c[2]**2
for N, M in zip(S, S[1:]):
    ratio = weight(M, z) / weight(N, z)
    assert h(N) is None or ratio <= h(N)
    assert h(M) == 0 or 1 / ratio <= 1 / h(M)

# interaction: identity fails (negative control)
S = closure((3, 3, 0), (1, 1, 0), (0, 0, 1))
z = [Fr(1), Fr(1), Fr(2)]
ex = lambda N: Fr(1, 2)**(N[2] * (N[2] - 1) // 2)
assert mean(S, z, lambda N: N[2], ex) != 2 * mean(S, z, lambda N: N[0] * N[1], ex)

# bosons: w(N+1)/w(N) = x (g+N)/(N+1)
g, x = 5, Fr(1, 3)
for n in range(8):
    assert comb(n+g, n+1) * x**(n+1) / (comb(n+g-1, n) * x**n) == x * Fr(g+n, n+1)
# one state each: the ratio depends on the total
def ratio_one_level(n, x=Fr(1, 2)):
    nb = sum(k * x**k for k in range(n+1)) / sum(x**k for k in range(n+1))
    return nb / (n - nb)
assert ratio_one_level(2) != ratio_one_level(6)

# bosons, g states per species, not dilute: the identity fails
g, x = 3, Fr(1, 3)
wb = [comb(2-k+g-1, 2-k) * comb(k+g-1, k) * x**k for k in range(3)]
assert sum(k*v for k, v in enumerate(wb)) != x * sum((2-k)*v for k, v in enumerate(wb))

# gravity column factor (u/2)coth(u/2)
import sympy as sp
u = sp.symbols('u', positive=True)
f1, f2 = (1 - sp.exp(-u)) / u, (1 - sp.exp(-2*u)) / (2*u)
assert sp.simplify((f2/f1**2 - u/2*(1+sp.exp(-u))/(1-sp.exp(-u)))) == 0
assert sp.limit(f2/f1**2, u, 0) == 1 and sp.N((f2/f1**2).subs(u, 3)) > 1.6

# only 2A<->2B from two A
S, z = closure((2, 0), (2, 0), (0, 2)), [Fr(1), Fr(2)]
assert S == [(0, 2), (2, 0)]
assert mean(S, z, lambda N: N[1]) / mean(S, z, lambda N: N[0]) == 4
print("F01 ok")

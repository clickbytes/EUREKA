"""R238/F01: exact checks of the bath route."""
from sympy import Rational as R, binomial, diff, exp, limit, log, series, symbols, oo, simplify

# exact marginal by brute-force counting: part with n quanta, N two-level units, M excitations
from itertools import combinations
N, M = 7, 4
for n in (0, 1, 2):
    assert sum(1 for c in combinations(range(N), M - n)) == binomial(N, M - n)
    ratio = binomial(N, M - n - 1) / binomial(N, M - n)
    assert ratio == R(M - n, N - M + n + 1)
assert R(M, N - M + 1) != R(M - 1, N - M + 2)  # negative control: no single beta
x = R(3, 4)
m = symbols("m", positive=True, integer=True)
assert limit((x * m) / ((1 - x) * m + 1), m, oo) == x / (1 - x) and x / (1 - x) > 1  # negative T
# fixed M, growing N: successive ratios keep the factor M-n
assert limit((4 - 1) * m / (m - 4 + 2) / (4 * m / (m - 4 + 1)), m, oo) == R(3, 4)

# classical ideal bath: ln p with beta = (n/2-1)/E
e, E, n = symbols("e E n", positive=True)
beta = (n / 2 - 1) / E
s = series((n / 2 - 1) * log(1 - e / E), e, 0, 3).removeO()
assert simplify(s - (-beta * e - (beta * e) ** 2 / (n - 2))) == 0
assert (1 - e / E) ** (R(2, 2) - 1) == 1  # n=2 flat
# premise models on eps=(0,1,2) at exp(-beta)=1/2
q = R(1, 2)
expo = lambda p: p[1] ** 2 == p[0] * p[2]
assert expo([1, q, q**2])  # control
assert not expo([h * q**i for i, h in enumerate((1, 2, 1))])  # EQW
assert not expo([a * q**i for i, a in enumerate((1, 3, 1))])  # PRD
assert not expo([1 + 1, q + R(1, 4), q**2 + R(1, 16)])  # SHL
assert not expo([1 - R(i, 10) for i in range(3)])  # LNR
# SUM: exponent beta*(E-eps)/(1+lambda); second difference depends on E
ex = [(E - i) / (1 + l) for i, l in enumerate((0, 1, 0))]
second = simplify(ex[0] - 2 * ex[1] + ex[2])
assert second == E - 1  # with the Jacobian, ln P has second difference beta*(E-1)+2 ln 2
# it can vanish at one E below 1; it is positive for E >= 1 and beta > 0
assert diff(second, E) != 0
# arithmetic mismatch: bath units of energy 2, part level 1
assert not any(2 * k == 2 * 5 - 1 for k in range(20))
print("PASS F01")

"""R230/F01: exact checks of the logarithm argument and its countermodels."""
from sympy import Rational as R, factorint, integer_log, log, simplify

# bracketing used in the proof: |a/b - ln n/ln 2| <= 1/b
for n in (3, 5, 7, 10, 97):
    for b in (1, 7, 40):
        a = integer_log(n**b, 2)[0]
        assert 2**a <= n**b < 2 ** (a + 1)
        assert R(a, b) * log(2) <= log(n) < R(a + 1, b) * log(2)

# drop A4: exponent of 2 is additive on products but not monotone
g = lambda n: factorint(n).get(2, 0)
assert all(g(m * n) == g(m) + g(n) for m in range(1, 30) for n in range(1, 30))
assert g(2) > g(3)
# drop A3
f = lambda n: n - 1
assert all(f(n + 1) >= f(n) for n in range(1, 30)) and f(6) != f(2) + f(3)
# drop A2: composite count m+n-1
assert all(f(m + n - 1) == f(m) + f(n) for m in range(1, 30) for n in range(1, 30))

# drop A1: Renyi-2 and Shannon are both additive and agree on uniform p only
H = lambda p: -sum(x * log(x) for x in p)
H2 = lambda p: -log(sum(x * x for x in p))
prod = lambda p, q: [x * y for x in p for y in q]
p, q = [R(3, 4), R(1, 4)], [R(1, 3), R(2, 3)]
assert abs((H2(prod(p, q)) - H2(p) - H2(q)).evalf(50, chop=True)) < 1e-40
assert abs((H(prod(p, q)) - H(p) - H(q)).evalf(50, chop=True)) < 1e-40
for u in ([R(1, 2)] * 2, [R(1, 5)] * 5):
    assert simplify(H(u) - H2(u)) == 0
assert (H(p) - H2(p)).evalf() > 0.05  # negative control
print("PASS F01")

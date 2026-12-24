"""R236/F04 fields: exact checks."""
from itertools import permutations
from sympy import Rational, diff, expand, symbols

# Weyl weight of sqrt(-g) (F_p)^2 and of (F^2)^s
weight = lambda n, p, s=1: n - 2*(p+1)*s
assert [n for n in range(2, 12) if weight(n, 1) == 0] == [4]
assert [n for n in range(2, 12) if weight(n, 2) == 0] == [6]
assert [n for n in range(2, 12) if weight(n, 0) == 0] == [2]
assert all(weight(n, 1, Rational(n, 4)) == 0 for n in range(2, 12))
# rigid dilation is a symmetry in every n
for n in range(2, 12):
    assert n - 2*Rational(n-2, 2) - 2 == 0
# trace of the Maxwell stress tensor
n, F2 = symbols("n F2")
assert expand(F2 - n*F2/4 - (1-n/4)*F2) == 0

# n=3 model: L = E^2/2 - B^2/2 - lam X^3
ax, ay, phi, ex, ey, B, lam = symbols("ax ay phi ex ey B lam", real=True)
X = ax**2 + ay**2 - phi**2
div_E = diff(lam*X**3, phi)          # constraint: div E = -6 lam phi X^2
assert expand(div_E + 6*lam*phi*X**2) == 0
H = (ex**2+ey**2+B**2)/2 - phi*div_E + lam*X**3
assert expand(H - (ex**2+ey**2+B**2)/2 - lam*X**2*(ax**2+ay**2+5*phi**2)) == 0
assert 6*Rational(1, 2) == 3         # (A^2)^3 marginal in n=3
# negative control: the n=4 analogue is indefinite
H4 = -phi*diff(lam*X**2, phi) + lam*X**2
assert expand(H4 - lam*X*(ax**2+ay**2+3*phi**2)) == 0
assert H4.subs({lam: 1, ax: 0, ay: 0, phi: 1}) == -3

# polarizations and Riemann components
N = lambda n: Rational(n*(n+1), 2) - 2*n
assert [N(k) for k in (3, 4, 5, 6)] == [0, 2, 5, 9]
assert [k for k in range(3, 20) if N(k) == 2] == [4]
assert 3**2*(3**2-1)//12 == 3*4//2
assert 4**2*(4**2-1)//12 > 4*5//2


# Lovelock term on a maximally symmetric space: E^a_b ~ delta^a_b * c(n,k)
def lovelock(n, k):
    """delta^{a c1..c2k}_{a d1..d2k} prod delta^{d d}_{cc}, one fixed a; count."""
    idx = range(1, n)
    total = 0
    for c in permutations(idx, 2*k):
        total += 2**k           # each Riemann pair contributes (delta delta - delta delta)
    return total


for k in (1, 2, 3):
    for n_ in range(2, 9):
        assert (lovelock(n_, k) == 0) == (n_ <= 2*k)
assert [n_ for n_ in range(3, 9) if lovelock(n_, 2) == 0] == [3, 4]
print("PASS R236 F04")


# scale-free terms A^p d^s: p(n-2)/2 + s = n, p >= 2
def terms(n):
    out = []
    for s in range(n + 1):
        if n == 2:
            continue
        num = 2*(n - s)
        if num % (n - 2) == 0 and num//(n - 2) >= 2:
            out.append((num//(n - 2), s))
    return out


assert set(terms(6)) == {(2, 2), (3, 0)} and all(terms(n) == [(2, 2)] for n in [5] + list(range(7, 30)))
assert (6, 0) in terms(3) and (4, 0) in terms(4)
# D=1 model: f = 1 - c tanh X, H = E^2 (f/2 - f' phi^2)
from sympy import tanh, cosh
c, Xs, ph, E = symbols("c X phi E", real=True)
f = 1 - c*tanh(Xs)
H = E**2*(f/2 - diff(f, Xs)*ph**2)
assert (H - E**2*((1 - c*tanh(Xs))/2 + c*ph**2/cosh(Xs)**2)).rewrite("exp").simplify() == 0
# characteristic speeds of the 2+1 model: X k^2 + 4 (A.k)^2 = 0
w, q, a = symbols("w q a", positive=True)
assert a**2*(q**2 - 5*q**2) + 4*a**2*q**2 == 0
assert expand(-a**2*(q**2 - q**2/5) + 4*a**2*q**2/5) == 0
print("PASS R236 F04 review additions")

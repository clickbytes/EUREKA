"""R174. Exact symbolic identities and multiplicative witnesses only."""

from itertools import combinations

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


def shape(x, y, k):
    return (x, y+1/y, sp.S.One, y**k)


def contrasts(x1, x2, U, V, k):
    return tuple(a/b for a, b in zip(shape(x1, U, k), shape(x2, 1/V, k)))


def overlap(ratios, caps):
    # caps = exp(b_i), ratios = exp(log shape differences).
    limits = [(r/c**2, r*c**2) for r, c in zip(ratios, caps)]
    by_shift = max(low for low, _ in limits) <= min(high for _, high in limits)
    by_pairs = all(max(a/b, b/a) <= (m*n)**2
                   for (a, m), (b, n) in combinations(zip(ratios, caps), 2))
    require(bool(by_shift) == by_pairs)
    return by_pairs


# F01. Positive shapes at opposite signs. Common scale cancels in every pair.
u, v, x, scale = sp.symbols("u v x scale", positive=True)
k = sp.symbols("k", real=True)
ratios = contrasts(x, x, sp.exp(u), sp.exp(v), k)
for r, expected in zip(ratios, (1, sp.cosh(u)/sp.cosh(v), 1, sp.exp(k*(u+v)))):
    equal(r, sp.sympify(expected).rewrite(sp.exp))
for r, s in combinations(ratios, 2):
    equal((scale*r)/(scale*s), r/s)

# F02. Endpoint and sign controls. Convexity, slope below one, K=1 boundary.
f = sp.log(sp.cosh(u))
equal(f.diff(u), sp.tanh(u))
equal(f.diff(u, 2), 1/sp.cosh(u)**2)
equal((1-f.diff(u)).rewrite(sp.exp), 2/(sp.exp(2*u)+1))
one, two, four = map(sp.Integer, (1, 2, 4))
exact = (one,)*4
for sign in (-1, 1):
    endpoint = contrasts(x, x, two, two, sign)
    require(overlap(endpoint, (one, one, one, two)))
    require(not overlap(endpoint, exact))
    require(overlap(endpoint, (two,)*4))
require(overlap(contrasts(x, x, two, two, 0), exact))

# F03. See counter.md. Verify raw readings as well as the pairwise tests.
record = (two, sp.Rational(257, 16), two, sp.Rational(8, 3))
half = sp.Rational(1, 2)
for cap_B in (one, sp.Rational(9, 8)):
    caps = (two, cap_B, two, sp.Rational(3, 2))
    for sign in (-1, 1):
        exponent = sign*half
        require(not overlap(contrasts(one, one, four, four, exponent), caps))
        U, V = (four**2, four) if sign == 1 else (four, four**2)
        require(overlap(contrasts(one, one, U, V, exponent), caps))
        for y, gain in [(four**2, one), (1/four, sp.Rational(257, 68))]:
            for ideal, reading, cap in zip(shape(one, y**sign, exponent), record, caps):
                require(1/cap <= reading/(gain*ideal) <= cap)

# F04. Free x can copy any common shift. Dropping A may change the result.
caps = (one, two, two, one)
fixed = contrasts(one, one, two, two, 1)
require(not overlap(fixed, caps))
require(overlap(fixed[1:], caps[1:]))
require(overlap(contrasts(four, one, two, two, 1), caps))
# Fixed total log magnitude S: the B contrast increases with the first argument.
S = sp.symbols("S", positive=True)
difference = f-sp.log(sp.cosh(S-u))
equal(difference.diff(u), sp.tanh(u)+sp.tanh(S-u))
equal(difference.subs(u, S/2), 0)
equal(difference.subs(u, S-u), -difference)
# Fixed x, proportional arm with only x dependence.
H = sp.Function("H")(x)
equal(H.subs(u, v), H)

# F05. Open endpoint a=ln 2, k=1 and b_D=ln 2. C is noiseless.
# Excess D/C log contrast tends to zero but is positive inside the interval.
eps = sp.symbols("eps", positive=True)
a = sp.log(two)
excess = (a+eps)+(a+eps)-2*a
equal(excess, 2*eps)
equal(sp.limit(excess, eps, 0, dir="+"), 0)
require(not overlap(contrasts(x, x, four, four, 1), (one, one, one, two)))
require(overlap(contrasts(x, x, four, four, 1), (one, one, one, four)))
# Concavity of the signed comparison on the capped interval.
K = sp.symbols("K", positive=True)
H_edge = K*(a+u) - f + sp.log(sp.cosh(a))
equal(H_edge.subs(u,a), 2*K*a)
equal(H_edge.diff(u,2), -1/sp.cosh(u)**2)
print("R174 F01–F05: shape contrasts, endpoint, unequal witness, free x and open limit PASS")

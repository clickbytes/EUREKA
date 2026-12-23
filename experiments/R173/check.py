"""R173. Exact log residuals for ratios formed from shared raw channels."""

from itertools import combinations

import sympy as sp


def equal(left, right):
    error = sp.simplify(left - right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


def relative(values, ref):
    return tuple(value-values[ref] for value in values)


def feasible(residual, bounds):
    """Check all common shifts and the equivalent pairwise criterion."""
    lower = max(d-b for d, b in zip(residual, bounds))
    upper = min(d+b for d, b in zip(residual, bounds))
    pairs = all(abs(residual[i]-residual[j]) <= bounds[i]+bounds[j]
                for i, j in combinations(range(len(bounds)), 2))
    require(pairs == bool(lower <= upper))
    if pairs:
        for shift in (lower, upper):
            require(all(abs(d-shift) <= b for d, b in zip(residual, bounds)))
    return pairs


# F01. Include the reference row d_C=0. Changing C to A is a translation.
u, v, w, common = sp.symbols("u v w common", real=True)
errors = (u, v, w)
d = relative([common+e for e in errors], 2)
for i, e in enumerate(errors):
    equal(d[i], e-w)
    equal(relative(d, 0)[i], e-u)

# F02. The unknown shift belongs to every [d_i-b_i,d_i+b_i].
p, q = sp.symbols("p q", real=True)
a, b = sp.symbols("a b", nonnegative=True)
equal((p-a)-(q+b), (p-q)-(a+b))
for record, bounds, ok in [
        ((0, 0), (0, 0), True),
        ((0, 1), (0, 0), False),
        ((3, 0, 1, -2), (2, 1, 0, 3), True),
        ((3, 0, 1, -3), (2, 1, 0, 3), False)]:
    for ref in range(len(bounds)):
        require(feasible(relative(record, ref), bounds) == ok)

# F03. Difference of errors in [-b,b] covers [-2b,2b].
t = sp.symbols("t", real=True)  # |t| <= 1
equal(t*b-(-t*b), 2*t*b)
equal((p+common)-(q+common), p-q)


def overlap(delta, bounds):
    """Second candidate minus first in log units. Reconstruct the midpoint."""
    ok = feasible(delta, tuple(2*b for b in bounds))
    mid = tuple(sp.Rational(value, 2) for value in delta)
    require(ok == feasible(mid, bounds))
    require(ok == feasible(tuple(m-v for m, v in zip(mid, delta)), bounds))
    return ok


# Blind first two channels, with one noiseless comparison.
require(overlap((0, 0, 4), (0, 1, 2)))
require(not overlap((0, 0, 5), (0, 1, 2)))
require(overlap((7, 7, 7), (0, 0, 0)))

# F04. Marginal tests can accept incompatible extremes.
unit = (1, 1, 1)


def marginal(d, bounds):
    return all(abs(value) <= b+bounds[2] for value, b in zip(d, bounds))


for sign in (-1, 1):
    r = (2, sign*2, 0)
    delta = (4, sign*4, 0)
    require(marginal(r, unit) and marginal(tuple(-v for v in r), unit))
    require(feasible(r, unit) == (sign == 1))
    require(overlap(delta, unit) == (sign == 1))
require(relative((1, 1, -1), 2) == (2, 2, 0))
require(relative((-1, -1, 1), 2) == (-2, -2, 0))
c = sp.symbols("c", nonnegative=True)
equal((a+c)-(-b-c)-(a+b), 2*c)

# F05. Branch displacements vanish except on the fourth transition.
Y, x = sp.symbols("Y x", positive=True)
k = sp.symbols("k", real=True)
shape = (x, Y+1/Y, sp.S.One, Y**k)
change = [sp.log(value)-sp.log(value.subs(Y, 1/Y)) for value in shape]
for entry in change[:3]:
    equal(entry, 0)
equal(change[3], 2*k*sp.log(Y))
equal(change[3].subs(k, 0), 0)
# |k| ln Y at, below and above b_D+min(b_A,b_B,b_C)=3.
bounds = (1, 3, 4, 2)
for exponent in (-4, -3, -2, 0, 2, 3, 4):
    displacement = tuple(sp.simplify(v.subs({Y: sp.E, k: exponent})) for v in change)
    for ref in range(4):
        require(overlap(relative(displacement, ref), bounds) == (abs(exponent) <= 3))

print("R173 F01–F05: raw bounds, common shift, overlap, marginal failures and best comparison PASS")

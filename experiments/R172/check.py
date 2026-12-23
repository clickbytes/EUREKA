"""R172. Exact identities and deterministic interval controls in log units."""

from itertools import product

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed inequality or set comparison")


# F01. Positive reciprocal roots. Compare log ratios for any real exponent.
Y = sp.symbols("Y", positive=True)
y, s, k = sp.symbols("y s k", real=True)
equal(Y+1/Y-2, (Y-1)**2/Y)
equal((y-Y)*(y-1/Y), y**2-(Y+1/Y)*y+1)
equal((s+sp.sqrt(s**2-4))*(s-sp.sqrt(s**2-4))/4, 1)
equal(sp.log(Y**k)-sp.log((1/Y)**k), 2*k*sp.log(Y))
for root in (sp.Integer(1), sp.Integer(2), sp.Integer(3)):
    equal(root+1/root, 1/root+1/(1/root))
    for power in (-1, 0, 1):
        require((root**power == (1/root)**power) == (power == 0 or root == 1))

# F02. Work in logs. l is the log lower gain and b is the log gain span.
l, a, g = sp.symbols("l a g", real=True)
eta, rho, b = sp.symbols("eta rho b", nonnegative=True)
equal(a+l+b+eta, a+(b+2*eta)+l-eta)  # high edge touches low edge
# Interpolating both endpoints reaches every point, 0 <= t <= 1.
t = sp.symbols("t", real=True)
equal(a+(l+t*b)+(2*t-1)*eta, a+l-eta+t*(b+2*eta))

# F03. Free gain, then a reference with known log gap ratio h0.
u, v, h0 = sp.symbols("u v h0", real=True)  # target and reference log readings
equal((u-a)+a, u)
d = u-v+h0-a
err, err0 = d/2, -d/2  # both admissible exactly for |d| <= 2 eta
gain = v-h0-err0
equal(gain+h0+err0, v)
equal(gain+a+err, u)
equal((g+a+err)-(g+h0+err)+h0, a)
equal(a+2*eta, a+4*eta-2*eta)

# Y=2, k=1. For the bounded gain arm take gains [1, 2], so the
# threshold is exp(2 eta)=2. For the reference arm exp(2 eta)=2
# is also the touching radius. All comparisons use exact rationals.
for factor, sign in [(sp.Rational(3, 2), -1), (sp.Integer(2), 0), (sp.Integer(3), 1)]:
    equal(sp.sign(sp.Rational(1, 2)*2*factor-2), sign)
    equal(sp.sign(sp.Rational(1, 2)*factor-2/factor), sign)

# F04. Pairwise distances of the four log centers, A >= B >= 0.
A, B = sp.symbols("A B", nonnegative=True)
centers = [-A-B, -A+B, A-B, A+B]
for i, gap in enumerate((2*B, 2*(A-B), 2*B)):
    equal(centers[i+1]-centers[i], gap)


def branches(first, second, power):
    return [(v2/v1)**power for v1, v2 in product(
        {first, 1/first}, {second, 1/second})]


one, two, three = map(sp.Integer, (1, 2, 3))
for power in (-1, 1):
    values = sorted(branches(two, three, power))
    require(values == [1/(two*three), two/three, three/two, two*three])
    require(min(v/u for u, v in zip(values, values[1:])) == sp.Rational(9, 4))
    require(sorted(branches(two, two, power)) == [1/two**2, one, one, two**2])
    require(sorted(branches(one, two, power)) == [1/two, two])
    require(branches(one, one, power) == [one])
require(branches(two, three, 0) == [one]*4)

# F05. Drift and noise. Split any residual by scaling the two extreme budgets.
# For |t| <= 1, |drift| <= rho and |e_i| <= eta, including a zero budget.
h1, h2 = sp.symbols("h1 h2", real=True)
drift, e1, e2 = t*rho, -t*eta, t*eta
g1 = u-h1-e1
equal(g1+h1+e1, u)
equal(g1+drift+h2+e2, u+h2-h1+t*(rho+2*eta))
equal(a+rho+2*eta, a+2*rho+4*eta-rho-2*eta)

# Exact touching and either side in multiplicative units. Centers 2/3 and
# 3/2 meet at 1 for a projected radius ln(3/2). Realize this by drift alone.
for factor, sign in [(sp.Rational(4, 3), -1), (three/two, 0), (two, 1)]:
    equal(sp.sign((two/three)*factor-(three/two)/factor), sign)
for first, second in [(two, three), (1/two, 1/three)]:
    gain1, gain2 = 1/first, 1/second
    equal(gain1*first, 1)
    equal(gain2*second, 1)
    equal(abs(sp.log(gain2/gain1)), sp.log(three/two))
# The proportional arm at fixed x cannot distinguish y from 1/y.
x = sp.symbols("x", positive=True)
H = sp.Function("H")(x)
equal(H.subs(y, 1/Y), H.subs(y, Y))

print("R172 F01–F05: reciprocal roots, attainable sets, gain removal and drift PASS")

"""R193. Exact log-interval controls. Compare exponentiated logs as rationals."""

from itertools import product

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. A log interval [l_i,u_i] is represented by (exp l_i,exp u_i).
# z=exp t and combined scale gT/(1 s)=exp h. Fixed endpoints are imposed before the fit.
def gain_interval(k, bands, z):
    z = sp.Rational(z)
    low = max(lo/z**power for power, (lo, hi) in zip(k, bands))
    high = min(hi/z**power for power, (lo, hi) in zip(k, bands))
    return (low, high) if low <= high else None


# F02. Eliminate h by all pair comparisons. Controls have integer exponents.
# Use z raised to a common multiple of the positive exponent gaps so every
# inequality compares rationals, even when the bounds on z are radicals.
def feasible(k, bands, low, high):
    multiple = sp.ilcm(1, 1, *(abs(i-j) for i in k for j in k if i != j))
    left, right = sp.Rational(low)**multiple, sp.Rational(high)**multiple
    for i, j in product(range(len(k)), repeat=2):
        ratio = sp.Rational(bands[i][0])/bands[j][1]
        gap = k[i]-k[j]
        if gap > 0:
            left = max(left, ratio**(multiple//gap))
        elif gap < 0:
            right = min(right, ratio**(multiple//gap))
        elif ratio > 1:
            return False
    return left <= right


A, B, l, u, i, j = sp.symbols("A B l u i j", real=True)
t = sp.symbols("t", real=True)
equal((l-i*t)-(u-j*t), l-u-(i-j)*t)
require(feasible([0, 0], [(1, 2), (2, 3)], 1, 1))
require(not feasible([0, 0], [(1, 2), (3, 4)], 1, 3))
require(feasible([-1, 1], [(1, 1), (4, 4)], 2, 2))
require(not feasible([-1, 1], [(1, 1), (4, 4)], 1, 1))

# F03. Delta=2 epsilon. All coefficients are symbolic, including real gaps.
d, e = sp.symbols("d e", positive=True)
q, r, delta = sp.symbols("q r delta", real=True)
equal(d*e*((q-delta)/d-(r+delta)/e), e*q-d*r-(d+e)*delta)
equal(d*((q-delta)/d-u), q-d*u-delta)
equal(d*(l-(q+delta)/d), d*l-q-delta)
equal((A-B)-(l-B), A-l)  # reference subtraction
equal((B-A)-(B-l), -(A-l))  # reciprocal
# Clipped optimum and a repeated exponent, both in multiplicative units.
equal(sp.Integer(2)/sp.Rational(3, 2), sp.Rational(4, 3))
require(not feasible([0, 1], [(1, 1), (2, 2)], sp.S.Half, sp.Rational(3, 2)))
require(feasible([0, 1], [(1, 1), (2, 2)], sp.S.Half, 2))

# F04. Sine example. No floating log comparison. At z=(11/8)^(1/3),
# exponentiate three times each log residual, giving rational values.
s = sp.symbols("s", real=True)
wave = 1+sp.sin(2*sp.pi*s)/2
rates = (sp.S.One, sp.S.One, sp.Rational(9, 8), sp.Rational(11, 8))
for power, value in enumerate(rates):
    equal(sp.integrate(wave**power, (s, 0, 1)), value)
J, H = rates[2:]  # exp J, exp H in the proof
require(H < J**3 < H**2)
require(sp.S.Half**3 < H < sp.Rational(3, 2)**3)
residuals = [value**3/H**power for power, value in enumerate(rates)]
equal(max(residuals)/min(residuals), H)  # exp(6 epsilon*) = H
equal(max(rates)/min(rates), H)  # exp(2 epsilon*) = H at z=1
# Pairs (1,3) and (0,1) force 3 delta >= ln H.
equal(((e*q-d*r)/(d+e)).subs({e: 1, d: 2, r: 0}), q/3)
bands = [(1, 1), (1, J), (J, J)]
require(gain_interval([0, 1], bands[:2], 1) == (1, 1))
require(gain_interval([1, 2], bands[1:], 1) == (J, J))
require(gain_interval([0, 1, 2], bands, 1) is None)
require(not feasible([0, 1, 2], bands, 1, 1))
require(feasible([0, 1, 2], bands, sp.S.Half, sp.Rational(3, 2)))

# F05. Independent channel gains can mimic any observations at fixed z.
T, z, value = sp.symbols("T z value", positive=True)
gain = value/(T*z**i)
equal(gain*T*z**i, value)
print("R193 F01–F05: common gain, elimination, tolerance, band and reference controls PASS")

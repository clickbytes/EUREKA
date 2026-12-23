"""Sharp ratio and error tests for n windows with one common part (P104).

Rational endpoint arithmetic, with exact positive square roots for K contact.
All ratios refer to one admissible calibration line. For the log threshold
the nominal observations must already have that line.
"""
from fractions import Fraction as Q
import sympy as sp


def constituents(values):
    xs = tuple(map(Q, values))
    if len(xs) < 2 or min(xs) <= 0:
        raise ValueError("At least two positive constituent ratios are required")
    return xs


def vertex(xs, h):
    """Minimum allowed A weights give the limiting additional vertex."""
    xs = constituents(xs)
    h = Q(h)
    if h <= 0:
        raise ValueError("The intersection ratio must be positive")
    denominator = 1 + sum(max(0, h/x-1) for x in xs)
    numerator = h + sum(max(0, x-h) for x in xs)
    return numerator / denominator


def interval_fit(boxes, union, intersection):
    """Fixed-calibration [lower, upper] B/A intervals in all recordings."""
    bounds = [*boxes, union, intersection]
    if any(not 0 < lo <= hi for lo, hi in bounds):
        raise ValueError("Invalid closed positive interval")
    lower = constituents(lo for lo, _ in bounds[:-2])
    upper = constituents(hi for _, hi in bounds[:-2])
    if max(lo for lo, _ in bounds) <= min(hi for _, hi in bounds):
        return True
    return (union[0] < max(max(upper), vertex(upper, intersection[0]))
            and union[1] > min(min(lower), vertex(lower, intersection[1])))


def vertex_contact(xs, u, h):
    """Unique positive solution of K v(x,h/K)=u.

    Each branch ends at h/x_i. Scan the branches in increasing K, starting
    with all x_i below h/K. At a breakpoint either expression is valid.
    """
    ordered = sorted(xs)
    n = len(ordered)
    inverse_sum = sum(1/x for x in ordered)
    high_sum = Q(0)
    for k in range(n, -1, -1):
        p = n-k
        linear = (1-p)*h + (k-1)*u
        constant = u*h*inverse_sum
        if k:
            edge = h/ordered[k-1]
            if high_sum*edge**2 + linear*edge < constant:
                high_sum += ordered[k-1]
                inverse_sum -= 1/ordered[k-1]
                continue
        if high_sum == 0:
            return sp.Rational(constant / linear)
        return (sp.sqrt(linear**2 + 4*high_sum*constant)-linear)/(2*high_sum)
    raise ArithmeticError("No branch contained the required positive root")


def threshold(values, union, intersection):
    """Return exact K infimum and whether the physical fit includes it."""
    xs = constituents(values)
    u, h = Q(union), Q(intersection)
    if min(u, h) <= 0:
        raise ValueError("Union and intersection must be positive")

    def directional(ratios, target, shared):
        return min(target/max(ratios), vertex_contact(ratios, target, shared))

    direct = directional(xs, u, h)
    reciprocal = directional([1/x for x in xs], 1/u, 1/h)
    strict = max(direct, reciprocal)
    tie = max(*xs, u, h) / min(*xs, u, h)
    return max(1, strict), bool(strict < 1 or tie <= strict)

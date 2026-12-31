"""R616b. Deterministic analytical checks with rational gates and histories."""

from fractions import Fraction as Q
from itertools import product

from check import area, closed_form, contrast, moments, same, sample, train


def pos(x):
    return max(Q(0), x)


def symmetric_cost(a, b):
    small, large = sorted((a, abs(b)))
    return 2 * small**2 - Q(2, 3) * pos(2 * small - large)**2


def interpolate(clock, offsets):
    """Known physical left and right distances. Both zero selects the centre."""
    out = []
    for (t, c), (left, right) in zip(clock, offsets, strict=True):
        if min(left, right) < 0:
            raise ValueError("bracketing requires opposite sides or a coincident sample")
        if left + right == 0:
            out.append((t, c))
        else:
            out += [(t-left, c*right/(left+right)), (t+right, c*left/(left+right))]
    return out


def extremizer(t, cross):
    """Curvature +1 inside [-cross,cross], -1 outside, almost everywhere."""
    return t*t/2 - pos(abs(t)-cross)**2


def single_cross_average(x, halfwidth):
    """Box average of -u|u|/2 for u centred at x."""
    if not halfwidth:
        return -x*abs(x)/2
    return (abs(x-halfwidth)**3 - abs(x+halfwidth)**3)/(12*halfwidth)


def double_cross_average(x, w, cross):
    """Direct exact integration of extremizer over a box."""
    def primitive(t):
        return t**3/6 - pos(t-cross)**3/3 + pos(-t-cross)**3/3
    return (primitive(x+w)-primitive(x-w))/(2*w)


def verify():
    offsets = [Q(0), Q(1,10), Q(1,2), Q(3,4), Q(1), Q(3,2), Q(2), Q(3)]
    for a, frac in product([Q(1), Q(7,3)], offsets):
        b = a*frac
        clock = train(a, Q(0))
        force = interpolate(clock, [(b, b)]*3)
        gates = contrast(clock, force)
        cost = symmetric_cost(a, b)
        same(area(gates), cost)
        same(cost <= closed_form(a, b), True)
        cross = (a+b)/3 if max(a,b) < 2*min(a,b) else min(a,b)
        same(sample(gates, lambda t: extremizer(t, cross)), cost)
        if a == 1:
            print("b/a", frac, "one-sided", closed_form(a, b), "bracket", cost)
    print("PASS 1 direct histories and exact kernels at 16 spacing-delay pairs")

    clock = train(Q(1), Q(0))
    pairs = [(Q(1,5), Q(1,4)), (Q(1,3), Q(1,5)), (Q(0), Q(1,7))]
    force = interpolate(clock, pairs)
    gates = contrast(clock, force)
    same(moments(gates), (0,0))
    expected = sum(abs(c)*left*right/2 for (_,c),(left,right) in zip(clock,pairs))
    same(area(gates), expected)
    same(expected, Q(11,120))
    same(sample(gates, lambda t: extremizer(t, Q(1,2))), expected)
    same(area(contrast(clock, interpolate(clock, [(Q(0),Q(0))]*3))), 0)
    # One missing side per gate. No within-gate positive interpolation.
    same(moments([(Q(1,5), Q(1))]), (1, Q(1,5)))
    print("PASS 2 asymmetric gates, coincident times, missing side and sharp witness")

    eps = Q(1,10)
    for shift in (-eps, eps):
        stretched = train(1+shift, Q(0))
        delta = contrast(clock, stretched)
        same(moments(delta), (0,0))
        same(area(delta), abs(2*shift + shift**2))
        same(sample(delta, lambda t: t*t/2), -2*shift - shift**2)
    wrong = [(t + (eps if t == 1 else 0), c) for t,c in clock]
    delta = contrast(clock, wrong)
    same(area(delta), None)
    same(moments(delta), (0, -eps))
    # k=h=1, d=3, field slope 5, instrument drift -2.
    observed = 3*sample(clock, lambda t: 5*t) - sample(wrong, lambda t: (-2+3*5)*t)
    same(observed, -13*eps)
    print("PASS 3 nonconstant time stretch and single-tag drift leakage")

    b = Q(1,2)
    one = contrast(clock, train(Q(1), b))
    for w, expected in [(Q(0), Q(7,8)), (Q(1,4), Q(5,6)), (Q(1), Q(95,192))]:
        witness = sample(one, lambda t: single_cross_average(t-b/2, w))
        same(witness, expected)
        # Exact triangular convolution via truncated cubics.
        if w:
            x = b/2
            def H(y):
                return (pos(y+1)**3 - 2*pos(y)**3 + pos(y-1)**3)/6
            same((H(x+w)-H(x-w)-H(-x+w)+H(-x-w))/w, expected)
    b = Q(1,4)
    two = contrast(clock, interpolate(clock, [(b,b)]*3))
    same(sample(two, lambda t: double_cross_average(t,Q(1,4),Q(1,2))), 2*b*b)
    print("PASS 4 direct box averages, kernel convolution, bracketing at touching supports")

    # Extrapolation from t+r and t+s: signed weights reproduce an affine line
    # but amplify additive error. Positive times in seconds.
    r, s = Q(1), Q(11,10)
    outside = [(r, s/(s-r)), (s, -r/(s-r))]
    same(moments(outside), (1,0))
    same(sum(abs(w) for t,w in outside), 21)
    same(sample(outside, lambda t: Q(1) if t == r else Q(-1)), 21)
    same(sample(outside, lambda t: t*t/2), -r*s/2)
    print("PASS 5 signed extrapolation and 21-fold single-gate additive error")


if __name__ == "__main__":
    verify()

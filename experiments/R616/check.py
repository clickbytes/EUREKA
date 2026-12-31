"""R616. Rational point-gate controls only. No fitted data or simulations."""

from fractions import Fraction as Q
from itertools import product


def same(got, expected):
    if got != expected:
        raise ArithmeticError((got, expected))


def sample(gates, signal):
    return sum((w * signal(t) for t, w in gates), Q(0))


def moments(gates):
    return sample(gates, lambda t: 1), sample(gates, lambda t: t)


def area(gates):
    """Integral of the absolute second-order Peano kernel, in seconds squared."""
    if moments(gates) != (0, 0):
        return None  # divergent supremum for a free affine component
    knots = sorted({t for t, _ in gates})
    total = Q(0)
    for left, right in zip(knots, knots[1:]):
        p, q = (sample(gates, lambda t: max(t - s, Q(0))) for s in (left, right))
        if p * q < 0:
            # Two triangles separated by an internal zero.
            total += (right - left) * (p*p + q*q) / (2 * abs(p - q))
        else:
            total += (right - left) * (abs(p) + abs(q)) / 2
    return total


def train(a, offset):
    return [(offset-a, Q(1)), (offset, Q(-2)), (offset+a, Q(1))]


def contrast(clock, force):
    return clock + [(t, -w) for t, w in force]


def closed_form(a, delta):
    b = abs(delta)
    return 2*a*b - b*b/2 if b <= 2*a else 2*a*a


def raw_residual(clock, force, beta, k, d, h):
    # Clock affine zero and independent affine accelerometer drift.
    y = sample(clock, lambda t: 7 - 3*t + k*h*beta(t))
    eta = sample(force, lambda t: -3 + 2*t + d*beta(t))
    return d*y - k*h*eta


def checks():
    a, offset = Q(1), Q(1, 2)
    clock = train(a, Q(0))
    force = train(a, offset)
    missing = contrast(clock, force[:-1])
    jitter = contrast(clock, [force[0], force[1], (force[2][0]+Q(1, 8), Q(1))])
    same(moments(missing), (1, Q(3, 2)))
    same(moments(jitter), (0, Q(-1, 8)))
    same(area(missing), None)
    same(area(jitter), None)
    same(sample(missing, lambda t: 71), 71)
    same(sample(jitter, lambda t: 72*t), -9)
    print("PASS 1 missing and mistimed gates leak constant and linear terms")

    same(area([]), 0)
    same(area(clock), 1)
    same(area(contrast(clock, clock)), 0)
    same(area(contrast(clock, force)), Q(7, 8))
    # Unequally weighted, asymmetric, affine-annihilating check.
    asymmetric = [(Q(-2), Q(1)), (Q(0), Q(-3)), (Q(1), Q(2))]
    same(area(asymmetric), 3)
    same(sample(asymmetric, lambda t: t*t/2), 3)
    print("PASS 2 exact kernel areas on single, equal, shifted and irregular gates")

    cases = 0
    values = [Q(0), Q(1,2), Q(-1,2), Q(1), Q(2), Q(3)]
    for a, frac in product([Q(1), Q(3, 7)], values):
        delta = a*frac
        clock = train(a, Q(0))
        force = train(a, delta)
        gates = contrast(clock, force)
        cost = area(gates)
        same(cost, closed_form(a, delta))
        same(cost <= area(clock) + area(force), True)
        same(sample(gates, lambda t: 5+7*t+3*t*t), 0)
        # Direct smooth witness in the curvature class, |beta''| <= 1.
        denom = 6*(a + abs(delta))
        same(sample(gates, lambda t: t**3/denom), -6*a*a*delta/denom)
        # Independent direct substitution of the extremizer, no integration.
        def extremal(t):
            u = t - delta/2
            return (-1 if delta >= 0 else 1)*u*abs(u)/2
        same(sample(gates, extremal), cost)
        for k, d, h in product([Q(2), Q(-2), Q(0)],
                               [Q(1,3), Q(-1,3), Q(0)],
                               [Q(1,7), Q(-1,7), Q(0)]):
            observed = raw_residual(clock, force, extremal, k, d, h)
            same(observed, k*d*h*cost)
            # Charge-matched scalar, evaluated as two separate test-body levels.
            q_a, q_b = Q(4) + d, Q(4)
            y = sample(clock, lambda t: k*h*extremal(t))
            body_a = sample(force, lambda t: q_a*extremal(t))
            body_b = sample(force, lambda t: q_b*extremal(t))
            same(d*y - k*h*(body_a - body_b), observed)
            cases += 1
    print("PASS 3 delay law and witnesses at 12 scaled delay settings")
    print("PASS 4 signed gains, zero responses and matched scalar:", cases, "controls")

    # Exact endpoint and an epsilon beyond, single bounded additive error.
    radius, error = Q(7, 8), Q(1, 8)
    for sign in (-1, 1):
        endpoint = sign * (radius + error)
        same(abs(endpoint) > radius + error, False)
        same(abs(endpoint + sign*Q(1, 1000)) > radius + error, True)
        same(abs(endpoint) > error, True)  # ignoring timing gives a false rejection
    print("PASS 5 strict rejection, equality, both signs and ignored delay")


if __name__ == "__main__":
    checks()

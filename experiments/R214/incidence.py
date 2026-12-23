"""Exact rational controls for R214 incidence-share characterizations.

This worker file checks finite identities and constructive sufficiency examples;
it is not a physical response model or a numerical simulation.
"""
from fractions import Fraction as Q
from itertools import combinations


def common_atoms(x):
    """Return exclusive atoms and the triple-common atom from window shares."""
    h = (sum(x) - 1) / 2
    a = tuple(xi - h for xi in x)
    assert h > 0 and all(ai > 0 for ai in a)
    assert h + sum(a) == 1
    assert tuple(a[i] + h for i in range(3)) == tuple(x)
    return a, h


def pair_atoms(x):
    """Construct six positive atoms from pair-arm shares in the open domain."""
    assert len(x) == 3 and all(0 < xi < 1 for xi in x)
    s = sum(x)
    assert 1 < s < 2
    ptotal = s - 1
    # Edge fractions t_i denote the pair atom opposite vertex i.
    lower = tuple(max(Q(0), 1 - xi / ptotal) for xi in x)
    slack = 1 - sum(lower)
    assert slack > 0
    t = tuple(li + slack / 3 for li in lower)
    opposite = tuple(ptotal * ti for ti in t)
    # opposite[0]=p23, opposite[1]=p13, opposite[2]=p12
    p12, p13, p23 = opposite[2], opposite[1], opposite[0]
    a = (x[0] - p12 - p13, x[1] - p12 - p23, x[2] - p13 - p23)
    assert all(v > 0 for v in (*a, p12, p13, p23))
    assert sum(a) + p12 + p13 + p23 == 1
    assert (a[0]+p12+p13, a[1]+p12+p23, a[2]+p13+p23) == tuple(x)
    return a, (p12, p13, p23)


def common_admissible(x):
    h = (sum(x) - 1) / 2
    return h > 0 and all(xi > h for xi in x)


def pair_admissible(x):
    return all(0 < xi < 1 for xi in x) and 1 < sum(x) < 2



def capped_weight_sum(weights, caps, mass, descending=False):
    """Closed knapsack extremum at fixed mass, used only as a limit."""
    order = sorted(range(len(weights)), key=lambda i: weights[i], reverse=descending)
    remaining = mass
    total = Q(0)
    for i in order:
        take = min(caps[i], remaining)
        total += weights[i] * take
        remaining -= take
    assert remaining == 0
    return total


def pair_ratio_feasible(r, u):
    """Share-free exact criterion for pair-only incidence at fixed ratios."""
    caps = tuple(min(Q(1), u / ri) for ri in r)
    capacity = sum(caps)
    if capacity <= 1:
        return False
    low = capped_weight_sum(r, caps, Q(1), descending=False)
    high = capped_weight_sum(r, caps, min(Q(2), capacity), descending=True)
    # Both extrema are limiting only: all share and atom inequalities are open.
    return low < 2 * u and high > u


def main():
    # A strictly positive common-arm example.
    x = (Q(1, 2), Q(3, 5), Q(7, 10))
    a, h = common_atoms(x)
    assert (a, h) == ((Q(1, 10), Q(1, 5), Q(3, 10)), Q(2, 5))

    # Exact constructive pair-arm examples, including asymmetric boundaries.
    for x in (
        (Q(1, 2), Q(3, 5), Q(7, 10)),
        (Q(1, 100), Q(99, 100), Q(99, 100)),
        (Q(7, 20), Q(7, 10), Q(9, 10)),
    ):
        assert pair_admissible(x)
        pair_atoms(x)

    # Exact share-free ratio criterion controls.
    assert pair_ratio_feasible((Q(2), Q(3), Q(5)), Q(3))
    assert not pair_ratio_feasible((Q(2), Q(3), Q(5)), Q(100))
    assert not pair_ratio_feasible((Q(2), Q(3), Q(5)), Q(1, 10))

    # Necessary exclusions for each arm.
    assert not common_admissible((Q(3, 10), Q(3, 10), Q(3, 10)))
    assert not pair_admissible((Q(3, 10), Q(3, 10), Q(3, 10)))
    assert not pair_admissible((Q(1, 10), Q(1, 10), Q(1, 10)))
    print("PASS R214 incidence rational controls")


if __name__ == "__main__":
    main()

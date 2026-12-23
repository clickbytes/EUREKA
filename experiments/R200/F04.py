"""R200/F04. Exact free-gain threshold for three positive rational count columns.

The output of threshold is ((d,k), attained), where q_inf=d**(1/k),
q=exp(2 epsilon). All comparisons use rational powers without logarithms.
"""
from fractions import Fraction as Q
from functools import cmp_to_key


def compare(x, y):
    """Compare x[0]**(1/x[1]) and y[0]**(1/y[1]) for positive inputs."""
    delta = x[0]**y[1] - y[0]**x[1]
    return (delta > 0) - (delta < 0)


key = cmp_to_key(compare)
orders = ((0, 2, 1), (1, 2, 0))  # third column is the union


def boundary_limit(ratios, order, branch):
    """Seven nodes: origin, three log y, three log z. Keep all parallel arcs."""
    assert branch in ("flat", "ray", "left", "right", "common")
    edges = [[] for _ in range(7)]

    def band(a, b, d):
        # log(b-value) - log(a-value) in log(d) +/- log(q)
        edges[a].append((b, d, 1))
        edges[b].append((a, 1/d, 1))

    for i, (x, y, z) in enumerate(ratios):
        band(0, i+1, y)
        band(0, i+4, z)
        band(i+4, i+1, x)
    for i, j, side in zip(order, order[1:], ("left", "right")):
        # y_i <= y_j and z_j <= z_i, so x_i <= x_j.
        edges[j+1].append((i+1, Q(1), 0))
        edges[i+4].append((j+4, Q(1), 0))
        if branch in ("flat", side, "common"):
            edges[i+1].append((j+1, Q(1), 0))
        if branch in ("ray", side, "common"):
            edges[j+4].append((i+4, Q(1), 0))

    def cycles(start, path, product, k):
        for end, d, count in edges[path[-1]]:
            if end == start:
                if k+count:
                    yield 1/(product*d), k+count
                else:
                    assert product*d == 1
            elif end > start and end not in path:
                yield from cycles(start, path+(end,), product*d, k+count)

    limits = (value for start in range(7)
              for value in cycles(start, (start,), Q(1), 0))
    return max((Q(1), 1), max(limits, key=key), key=key)


def threshold(columns):
    assert len(columns) == 3
    assert all(len(col) == 3 and min(col) > 0 for col in columns)
    ratios = [(Q(b)/Q(a), Q(c)/Q(a), Q(c)/Q(b)) for a, b, c in columns]
    x, y, z = zip(*ratios)
    if x[0] == x[1] == x[2]:
        return (max(y)/min(y), 2), True
    for i, u, j in orders:
        if x[i] < x[u] < x[j]:
            # R199 strip thresholds in K=q². Use one scale for A and B.
            w = (x[u]-x[i])/(x[j]-x[i])
            chord = (1-w)*y[i]+w*y[j]
            weak = max(y[u]/chord, chord/y[u])
            strict = max(max(y[a]/y[b], z[b]/z[a])
                         for a, b in ((i, u), (u, j), (i, j)))
            return (max(weak, strict), 2), weak > strict
    limits = [boundary_limit(ratios, order, branch) for order in orders
              for branch in ("flat", "ray", "left", "right")]
    best = min(limits, key=key)
    common = boundary_limit(ratios, orders[0], "common")
    assert compare(common, best) >= 0
    return best, compare(common, best) == 0


def check(columns, d, k, attained):
    actual, flag = threshold(columns)
    assert compare(actual, (d, k)) == 0 and flag == attained
    reverse = columns[1], columns[0], columns[2]
    exchanged = [(b, a, c) for a, b, c in columns]
    rescaled = [tuple((i+2)*x for x in col) for i, col in enumerate(columns)]
    for other in (reverse, exchanged, rescaled):
        root, status = threshold(other)
        assert compare(root, actual) == 0 and status == flag


if __name__ == "__main__":
    check(((1,1,2), (1,2,3), (2,3,5)), 1, 1, True)
    check(((1,1,2), (2,2,4), (5,5,10)), 1, 1, True)
    check(((1,1,2), (1,1,3), (1,1,2)), Q(3,2), 2, True)
    check(((1,1,2), (1,3,Q(7,2)), (1,2,3)), Q(12,11), 2, True)
    check(((1,1,1), (1,3,1), (1,2,1)), 1, 1, False)
    check(((1,1,2), (1,2,3), (1,1,2)), 1, 1, False)
    check(((1,1,2), (1,2,3), (1,3,4)), Q(3,2), 2, False)
    check(((1,1,2), (1,1,2), (1,4,5)), 2, 1, True)
    hard = ((1,1,3), (1,2,1), (1,8,1))
    check(hard, 12, 3, False)
    q = Q(9,4)
    assert q**3 < 12 and q**2 > 4
    for a,b,c in hard:
        assert c/q <= Q(3,2)*a+Q(1,16)*b <= c*q
    print("PASS F04 positive R199 branches, eight log-graph limits, strict and tied contacts")
    print("PASS F04 cube-root obstruction, reversed order, exchanged channels, column scaling")

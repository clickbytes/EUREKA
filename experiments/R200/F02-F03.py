"""R200/F02-F03. Exact rational controls for a calibrated two-window union."""
from fractions import Fraction as Q


def point(column):
    return tuple((value, value) for value in column)


def projection(box, alpha, beta):
    """Project the intersection of one closed count box and the response plane."""
    if alpha <= 0 or beta <= 0 or not all(0 < lo <= hi for lo, hi in box):
        return None
    (al, au), (bl, bu), (cl, cu) = box
    if cu <= beta*bl:
        return None
    lo = max(Q(bl, au), (Q(cl, au)-alpha)/beta, Q(alpha*bl, cu-beta*bl))
    hi = min(Q(bu, al), (Q(cu, al)-alpha)/beta)
    if cl > beta*bu:
        hi = min(hi, Q(alpha*bu, cl-beta*bu))
    return (lo, hi) if lo <= hi else None


def lift(box, x, alpha, beta):
    """One A must serve both ratios and all three intervals."""
    (al, _), (bl, _), (cl, _) = box
    y = alpha+beta*x
    a = max(al, bl/x, cl/y)
    column = (a, x*a, y*a)
    assert all(lo <= value <= hi for value, (lo, hi) in zip(column, box))
    return column


def choose(intervals):
    """Find either a common point or a strictly bracketed union ratio."""
    lower = max(lo for lo, hi in intervals)
    upper = min(hi for lo, hi in intervals)
    if lower <= upper:
        return lower, lower, lower
    ul, uu = intervals[2]
    for i, j in ((0, 1), (1, 0)):
        left, right = intervals[i][0], intervals[j][1]
        if left < right and left < uu and ul < right:
            union = min(uu, max(ul, (left+right)/2))
            assert left < union < right
            return (left, right, union) if i == 0 else (right, left, union)
    return None


def replay(columns, alpha, beta):
    """Recover gains, integrate two piecewise-constant histories and check nine counts."""
    first, second, union = columns
    x1, x2, xu = (Q(b, a) for a, b, c in columns)
    fraction = Q(1, 2) if x1 == x2 else (xu-x1)/(x2-x1)
    assert 0 < fraction < 1 and xu == (1-fraction)*x1+fraction*x2
    gains = (first[0]/((1-fraction)*union[0]), second[0]/(fraction*union[0]), Q(1))
    assert min(gains) > 0
    rho_c = Q(7)
    rho_a, rho_b = rho_c/alpha, rho_c/beta
    durations = (Q(2), Q(5))
    energies = [(a/(g*rho_a*t), b/(g*rho_b*t))
                for (a, b, _), g, t in zip(columns[:2], gains[:2], durations)]
    assert all(lam > 0 and v > 0 for lam, v in energies)
    actions = [(lam*t, v*t) for (lam, v), t in zip(energies, durations)]
    actions.append(tuple(map(sum, zip(*actions))))
    for observed, g, (L, V) in zip(columns, gains, actions):
        assert observed == (g*rho_a*L, g*rho_b*V, g*rho_c*(L+V))
    return gains


def fixed(boxes, alpha, beta):
    intervals = [projection(box, alpha, beta) for box in boxes]
    if None in intervals:
        return None
    xs = choose(intervals)
    if xs is None:
        return None
    columns = tuple(lift(box, x, alpha, beta) for box, x in zip(boxes, xs))
    return columns, replay(columns, alpha, beta)


def exact(columns):
    """Unknown positive calibration, singleton readings."""
    if any(value <= 0 for column in columns for value in column):
        return None
    (x1, y1), (x2, y2), (xu, yu) = [(Q(b, a), Q(c, a)) for a, b, c in columns]
    if x1 == x2:
        if xu != x1 or not y1 == y2 == yu:
            return None
        alpha, beta = y1/2, y1/(2*x1)
    else:
        beta = (y2-y1)/(x2-x1)
        alpha = y1-beta*x1
        if min(alpha, beta) <= 0 or yu != alpha+beta*xu:
            return None
        if not min(x1, x2) < xu < max(x1, x2):
            return None
    return alpha, beta, replay(columns, alpha, beta)


# F02. Plan controls, both orientations, endpoint failures and scale freedom.
first, second = (1, 1, 2), (1, 2, 3)
good = (first, second, (2, 3, 5))
bad = (first, second, (1, 3, 4))
assert exact(good) == exact((second, first, good[2])) == (1, 1, (1, 1, 1))
assert exact((first, second, (4, 6, 10))) == (1, 1, (Q(1, 2), Q(1, 2), 1))
assert exact(((1, 1, 5), (2, 6, 22), (3, 6, 24))) == (2, 3, (Q(2, 3), Q(4, 3), 1))
proportional = ((1, 2, 6), (2, 4, 12), (5, 10, 30))
assert exact(proportional) == (3, Q(3, 2), (Q(2, 5), Q(4, 5), 1))
assert fixed(tuple(map(point, proportional)), 2, 2) is not None
assert fixed(tuple(map(point, proportional)), 0, 3) is None
assert fixed(tuple(map(point, proportional)), 6, 0) is None
rejections = (
    bad, (first, second, first), (first, second, second),  # outside or tied
    (first, first, second), (first, (2, 2, 5), first),     # equal pure ratios
    (first, second, (2, 3, 6)),                            # off the common line
    ((1, 1, 1), (1, 2, 2), (2, 3, 3)),                   # zero intercept
    ((1, 1, 1), (1, 2, 1), (2, 3, 2)),                   # zero slope
    ((1, 1, 1), (1, 2, 3), (2, 3, 4)),                   # negative intercept
    ((1, 1, 3), (1, 2, 2), (2, 3, 5)),                   # negative slope
)
assert all(exact(columns) is None for columns in rejections)
assert exact((first, second, (0, 3, 5))) is None
print("PASS F02 positive line, strict union, reversed order, proportional tie, signs and nine-count replay")

# F03. R199's independent-window test and separately divided ratios both accept.
fixed_pair = (point(first), point(second))
tight = ((1, 2), (2, 4), (3, 3))
for (al, au), (bl, bu), (cl, cu) in (*fixed_pair, tight):
    assert al+bl <= cu and cl <= au+bu
assert Q(2, 2) <= Q(3, 2) <= Q(4, 1) and Q(3, 2) <= Q(5, 2) <= Q(3, 1)
assert projection(tight, 1, 1) == (2, 2)
assert fixed((*fixed_pair, tight), 1, 1) is None
loose = ((1, 2), (2, 4), (3, 4))
assert projection(loose, 1, 1) == (1, 3)
lifted = (Q(4, 3), 2, Q(10, 3))
assert fixed((*fixed_pair, loose), 1, 1) == ((first, second, lifted), (Q(3, 2), Q(3, 2), 1))
assert fixed((point(second), point(first), loose), 1, 1)[0] == (second, first, lifted)

# Both C/B constraints active, and the zero and negative denominator branches.
nonunit = ((1, 10), (2, 3), (13, 16))
lo, hi = projection(nonunit, 2, 3)
assert (lo, hi) == (Q(2, 5), Q(3, 2))
assert lift(nonunit, lo, 2, 3) == (5, 2, 16)
assert lift(nonunit, hi, 2, 3) == (2, 3, 13)
for cl in (1, 2):
    assert projection(((1, 3), (1, 2), (cl, 8)), 1, 1) == (Q(1, 3), 2)
for cu in (1, 2):
    assert projection(((1, 3), (2, 4), (1, cu)), 1, 1) is None
assert projection(((1, 2), (1, 2), (5, 6)), 1, 1) is None

# Closed common point and strict ordering are distinct branches.
def strip(left, right):
    return ((1, 1), (left, right), (1+left, 1+right))


tie = (strip(1, 2), strip(2, 3), strip(2, 2))
assert fixed(tie, 1, 1)[0] == (second, second, second)
assert fixed((strip(1, 1), strip(2, 3), strip(3, 4)), 1, 1) is None
assert fixed((strip(1, 1), strip(3, 3), strip(Q(5, 2), 3)), 1, 1)[0][2][1] == Q(5, 2)
assert fixed((strip(1, 1), strip(3, 3), strip(1, Q(3, 2))), 1, 1)[0][2][1] == Q(3, 2)
print("PASS F03 closed projections, shared-scale obstruction and rescue, nonunit calibration and endpoints")

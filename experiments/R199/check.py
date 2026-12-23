"""R199. Exact controls for positive calibration weights and closed count boxes."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. Counts are unchanged by a common calibration rescaling.
a, b, h, g, T, A, B = sp.symbols("alpha beta h g T A B", positive=True)
L, V = a*A/h, b*B/h
equal((h/a)*g*T*(L/(g*T)), A)
equal((h/b)*g*T*(V/(g*T)), B)
equal(h*(L+V), a*A+b*B)


def bands(columns, q=1):
    """Uniform log half-width with q = exp(2 epsilon)."""
    r = sp.sqrt(q)
    return [tuple((value/r, value*r) for value in column) for column in columns]


# F02. Construct and replay actual counts for each fixed pair of weights.
def replay(boxes, alpha, beta):
    if alpha <= 0 or beta <= 0:
        return None
    result = []
    for box in boxes:
        (al, au), (bl, bu), (cl, cu) = box
        low, high = alpha*al+beta*bl, alpha*au+beta*bu
        c = max(low, cl)
        if c > min(high, cu):
            return None
        z = sp.S.Zero if low == high else sp.cancel(sp.S(c-low)/(high-low))
        require(0 <= z <= 1)
        x, y = al+z*(au-al), bl+z*(bu-bl)
        for value, (lower, upper) in zip((x, y, c), box):
            require(0 < lower <= value <= upper)
        equal(alpha*x+beta*y, c)
        result.append((x, y, c))
    return result


# F03. Clip the closed relaxation of the mixing fraction, retaining singletons.
def interval(boxes):
    lo, hi = sp.S.Zero, sp.S.One
    for (_, au), (_, bu), (cl, _) in boxes:
        for (al, _), (bl, _), (_, cu) in boxes:
            constant = cl*al-cu*au
            slope = cl*(bl-al)-cu*(bu-au)
            if slope > 0:
                hi = min(hi, sp.cancel(-sp.S(constant)/slope))
            elif slope < 0:
                lo = max(lo, sp.cancel(-sp.S(constant)/slope))
            elif constant > 0:
                return None
    return (lo, hi) if lo <= hi else None


def solve(boxes):
    bounds = interval(boxes)
    if bounds is None:
        return None
    t = sum(bounds)/2
    if not 0 < t < 1:
        return None
    s = max(cl/((1-t)*au+t*bu) for (_, au), (_, bu), (cl, _) in boxes)
    require(replay(boxes, s*(1-t), s*t) is not None)
    return s*(1-t), s*t


for columns in ([(1, 2, 4)], [(1, 2, 4), (2, 4, 8)]):
    require(interval(bands(columns)) == (0, 1))
    require(solve(bands(columns)) is not None)
require(interval(bands([(1, 2, 4), (2, 4, 9)])) is None)
for t in (0, 1):
    endpoint = bands([(1, 1, 1), (1, 2, 1+t)])
    require(interval(endpoint) == (t, t))
    require(solve(endpoint) is None)

# Nonuniform boxes force s>=2 and both 2 alpha+beta, alpha+2 beta <=3.
# The diagonal reconstruction interpolates inside the last pair of pure intervals.
boxes = [((1, 2), (1, 2), (4, 5)), ((2, 3), (1, 3), (1, 3)),
         ((1, 3), (2, 3), (1, 3)), ((1, 3), (1, 5), (5, 6))]
require(interval(boxes) == (sp.S.Half, sp.S.Half))
require(solve(boxes) == (1, 1))
require(replay(boxes, 1, 1) == [(2, 2, 4), (2, 1, 3), (1, 2, 3), (2, 3, 5)])

# Original C=[5,6] also admits the corner (1,5,6). Narrowing C removes
# every pure corner while preserving the original diagonal witness.
require(1+5 == boxes[-1][2][1])
narrow = boxes[:-1]+[((1, 3), (1, 5), (5, sp.Rational(11, 2)))]
require(solve(narrow) == (1, 1))
require(replay(narrow, 1, 1)[-1] == (2, 3, 5))
(xlow, xhigh), (ylow, yhigh), (clow, chigh) = narrow[-1]
for x in (xlow, xhigh):
    for y in (ylow, yhigh):
        require(not clow <= x+y <= chigh)

# F04. Equal ranks, opposite verdicts. The positive control has a nonzero
# pure-row rectangle determinant, so free rank-one factors would fail.
good = [(1, 1, 2), (1, 2, 3)]
bad = [(1, 1, 2), (1, 2, 5)]
for columns in (good, bad):
    equal(sp.Matrix(columns).rank(), 2)
    equal(sp.Matrix(columns)[:, :2].det(), 1)
require(solve(bands(good)) == (1, 1))
require(interval(bands(bad)) is None)
q0 = sp.sqrt(5)/2
equal(sp.exp(2*sp.log(sp.Rational(5, 4))/4), q0)
require(interval(bands(bad, q0)) == (1, 1))
require(solve(bands(bad, q0)) is None)
q = sp.symbols("q", positive=True)
t = 5/(4*q**2)
equal(1-t, (4*q**2-5)/(4*q**2))
equal(2*q*(1+t)-5/q, (4*q**2-5)/(2*q))
equal(5*q-2*q*(1+t), (6*q**2-5)/(2*q))
q1 = sp.Rational(6, 5)
t1 = t.subs(q, q1)
require(replay(bands(bad, q1), 2*q1*(1-t1), 2*q1*t1) is not None)
require(solve(bands(bad, q1)) is not None)

# F05. Unit weights force 3q >= 5. Equality is attained in the closed box.
require(replay(bands(bad, q1), 1, 1) is None)
require(replay(bands(bad, sp.Rational(5, 3)), 1, 1) is not None)
for x, y, c in bad:
    gain = sp.Rational(c, x+y)
    require(gain > 0)
    equal(gain*(x+y), c)
# Duplicate event intervals would require equal pure ratios despite free gains.
equal((g*L)/(g*V), L/V)
require(solve(bands(good)) is not None and good[0][1] != good[1][1])

# F03. Exact threshold by envelope crossings. Positive observations only.
def best_spread(columns):
    points = {sp.S.Zero, sp.S.One}
    lines = [(sp.S(x)/c, sp.S(y-x)/c) for x, y, c in columns]
    for intercept, slope in lines:
        for other, gradient in lines:
            if slope == gradient:
                continue
            cut = sp.cancel((other-intercept)/(slope-gradient))
            if 0 < cut < 1:
                points.add(cut)

    def spread(t):
        values = [i+j*t for i, j in lines]
        return max(values)/min(values)

    threshold = min(spread(t) for t in points)
    return threshold, interval(bands(columns, sp.sqrt(threshold)))


# Open endpoints in both orientations, interior singleton, and a flat minimum.
require(best_spread(bad) == (sp.Rational(5, 4), (1, 1)))
require(best_spread([(y, x, c) for x, y, c in bad]) == (sp.Rational(5, 4), (0, 0)))
require(best_spread(good) == (1, (sp.S.Half, sp.S.Half)))
require(best_spread([(1, 2, 1), (2, 4, 4)]) == (2, (0, 1)))
require(best_spread([(1, 2, 4), (2, 4, 8)]) == (1, (0, 1)))

# Every pair of this triple fits exactly, but the array needs a positive budget.
triple = [(1, 1, 2), (1, 2, 3), (1, 3, sp.Rational(7, 2))]
for indices, weights in [((0, 1), (1, 1)),
                         ((0, 2), (sp.Rational(5, 4), sp.Rational(3, 4))),
                         ((1, 2), (2, sp.S.Half))]:
    pair = [triple[i] for i in indices]
    require(solve(bands(pair)) == weights)
require(solve(bands(triple)) is None)
K = sp.Rational(12, 11)
t0 = sp.Rational(3, 8)
require(best_spread(triple) == (K, (t0, t0)))
require(solve(bands(triple, sp.sqrt(K))) == (5*sp.sqrt(K)/4, 3*sp.sqrt(K)/4))
require(solve(bands(triple, sp.sqrt(sp.Rational(13, 12)))) is None)
# F05. The union constraint is additional to the mixture equations.
independent = [(1, 1, 2), (1, 2, 3), (1, 3, 4)]
require(solve(bands(independent)) == (1, 1))
w1, w2 = sp.symbols("w1 w2", positive=True)
union_gap = 3-(w1+2*w2)/(w1+w2)
equal(union_gap, (2*w1+w2)/(w1+w2))
require(sp.factor(union_gap).is_positive)
print("R199 F01–F05: count boxes, strict and attained thresholds, triple and union PASS")


# F03 supplement. Normalize only after eliminating the original count boxes.
def direct_budget(columns):
    from itertools import combinations

    points = sorted((sp.S(y)/x, sp.S(c)/x) for x, y, c in columns)
    closed = sp.S.One
    strict = sp.S.Zero
    for (xi, yi), (xj, yj) in combinations(points, 2):
        if xi == xj:
            closed = max(closed, yi/yj, yj/yi)
        else:
            strict = max(strict, yi/yj, xi*yj/(xj*yi))
    for (xi, yi), (xj, yj), (xk, yk) in combinations(points, 3):
        if xi < xj < xk:
            chord = ((xk-xj)*yi+(xj-xi)*yk)/(xk-xi)
            closed = max(closed, yj/chord, chord/yj)
    return max(closed, strict), closed > strict


def check_direct(columns, expected, attained):
    require(direct_budget(columns) == (expected, attained))
    budget, (lo, hi) = best_spread(columns)
    equal(budget, expected)
    require((lo <= hi and hi > 0 and lo < 1) == attained)
    require((solve(bands(columns, sp.sqrt(expected))) is not None) == attained)


check_direct([(3, 5, 7)], 1, True)
check_direct(good, 1, True)
check_direct(bad, sp.Rational(5, 4), False)
check_direct([(y, x, c) for x, y, c in bad], sp.Rational(5, 4), False)
check_direct([(1, 2, 1), (2, 4, 4)], 2, True)
check_direct([(1, 2, 4), (2, 4, 8)], 1, True)
check_direct(triple, sp.Rational(12, 11), True)
# Middle below its chord, with unequal spacings and permuted input.
check_direct([(1, 4, 5), (1, 1, 2), (2, 4, 5)], sp.Rational(6, 5), True)
# A repeated x and the chord both give 12/11. Equality survives.
check_direct([(2, 6, 7), (4, 8, 11), (1, 1, 2), (1, 2, 3)],
             sp.Rational(12, 11), True)
# Ties with a strict pair exclude equality, in either sign boundary.
check_direct([(1, 1, 2), (1, 2, 1), (1, 3, 2)], 2, False)
check_direct([(1, 1, 1), (1, 2, 4), (1, 3, 3)], 2, False)
check_direct([(1, 1, 2), (1, 2, 2)], 1, False)
check_direct([(1, 1, 1), (1, 2, 2)], 1, False)
print("R199 F03: direct pair and triple budgets, ties and attainment PASS")

# Independent checks of a strict tie and the reverse direction of interpolation.
check_direct([(1, 1, 2), (1, 2, 3), (1, 3, 2)], sp.Rational(3, 2), False)
check_direct([(1, 1, 2), (1, 1, 3), (1, 2, 2)], sp.Rational(3, 2), False)
reverse = [(1, 1, 2), (1, 2, sp.Rational(5, 2)), (1, 3, sp.Rational(7, 2))]
check_direct(reverse, sp.Rational(11, 10), True)

# Symmetric reconstruction stays in the original count box.
for data, budget in [(reverse, sp.Rational(11, 10)), (triple, K)]:
    boxes = bands(data, sp.sqrt(budget))
    alpha, beta = solve(boxes)
    for (x, y, c), box in zip(data, boxes):
        r = sp.sqrt(c/(alpha*x+beta*y))
        equal(alpha*r*x+beta*r*y, c/r)
        for actual, (low, high) in zip((r*x, r*y, c/r), box):
            require(low <= actual <= high)
print("R199 F03: tied bounds, reverse chord and symmetric count reconstruction PASS")

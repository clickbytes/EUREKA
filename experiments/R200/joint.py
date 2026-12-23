"""Exact analytical construction for three positive count boxes and a union.

Every return value concerns the model in PLAN.md. No sampling or fitting is used.
Inputs should have exactly comparable real endpoints, e.g. rational or algebraic.
"""

import sympy as sp


def ratios(box):
    """The two normalized coordinates satisfy six linear inequalities."""
    (al, au), (bl, bu), (cl, cu) = box
    assert 0 < al <= au and 0 < bl <= bu and 0 < cl <= cu
    al, au, bl, bu, cl, cu = map(sp.sympify, (al, au, bl, bu, cl, cu))
    return bl/au, bu/al, cl/au, cu/al, cl/bu, cu/bl


def ordered_pairs(order):
    """An order imposes weak own comparisons and strict earlier-to-later tests.

    None means the common-point branch: all pair comparisons are weak.
    """
    if order is None:
        return [(i, j, False) for i in range(3) for j in range(3)]
    return [(i, i, False) for i in range(3)] + [
        (i, j, True) for n, i in enumerate(order) for j in order[n+1:]
    ]


def linear_system(boxes, order):
    """Construct scalar tests and affine bounds on h=1/(alpha+beta).

    Endpoint pair (v0,v1,strict) denotes v0*(1-t)+v1*t and the bound's
    strictness. t=beta/(alpha+beta) is strictly between 0 and 1.
    """
    rr = [ratios(box) for box in boxes]
    scalar, lower, upper = [], [], []
    for i, j, strict in ordered_pairs(order):
        li, _, mi, _, _, ti = rr[i]
        _, uj, _, nj, sj, _ = rr[j]
        scalar.extend([(uj-li, strict), (nj-mi, strict), (ti-sj, strict)])
        lower.extend([(1/nj, li/nj, strict), (1/(uj*ti), 1/ti, strict),
                      (1/nj, 1/ti, strict)])
        upper.extend([(1/(li*sj), 1/sj, strict), (1/mi, uj/mi, strict),
                      (1/mi, 1/sj, strict)])
    return list(dict.fromkeys(scalar)), list(dict.fromkeys(lower)), list(dict.fromkeys(upper))


def nonnegative(value, strict):
    """Use exact comparisons. Unsupported symbolic ordering raises an error."""
    return bool(value > 0) if strict else bool(value >= 0)


def clip_parameter(rows, relaxed=False):
    lo, hi = sp.S.Zero, sp.S.One
    lo_closed = hi_closed = relaxed
    for left, right, strict in rows:
        strict = strict and not relaxed
        slope = sp.cancel(right-left)
        if slope >= 0 and slope <= 0:
            if not nonnegative(left, strict):
                return None
            continue
        root = sp.cancel(-left/slope)
        if slope > 0:
            if root > lo:
                lo, lo_closed = root, not strict
            elif root >= lo:
                lo_closed = lo_closed and not strict
        else:
            if root < hi:
                hi, hi_closed = root, not strict
            elif root <= hi:
                hi_closed = hi_closed and not strict
    if lo > hi or (lo >= hi and not (lo_closed and hi_closed)):
        return None
    return lo, hi, lo_closed, hi_closed


def calibration(boxes, order, relaxed=False):
    """Return (t,h) witness, or None, for an orientation or common-point branch.

    Relaxed mode is the closed threshold test only. Its witness can have
    a forbidden zero coefficient, and must not be used for reconstruction.
    """
    scalar, lower, upper = linear_system(boxes, order)
    if not all(nonnegative(d, strict and not relaxed) for d, strict in scalar):
        return None
    rows = [(u0-l0, u1-l1, ls or us)
            for l0, l1, ls in lower for u0, u1, us in upper]
    result = clip_parameter(rows, relaxed)
    if result is None:
        return None
    lo, hi, _, _ = result
    t = sp.simplify((lo+hi)/2)
    lower_h = max(sp.simplify(a*(1-t)+b*t) for a,b,_ in lower)
    upper_h = min(sp.simplify(a*(1-t)+b*t) for a,b,_ in upper)
    h = sp.simplify((lower_h+upper_h)/2)
    assert h > 0
    return t, h


def pure_interval(box, alpha, beta):
    lx, ux, ly, uy, lz, uz = ratios(box)
    assert alpha > 0 and beta > 0
    if not beta < uz:
        return None
    lo = max(lx, (ly-alpha)/beta, alpha/(uz-beta))
    hi = min(ux, (uy-alpha)/beta)
    if beta < lz:
        hi = min(hi, alpha/(lz-beta))
    return None if lo > hi else (lo, hi)


def recover(boxes, order, t, h):
    """Recover latent counts, weights of the union, and relative gains."""
    alpha, beta = sp.simplify((1-t)/h), sp.simplify(t/h)
    assert alpha > 0 and beta > 0
    intervals = [pure_interval(box, alpha, beta) for box in boxes]
    assert all(v is not None for v in intervals)
    if order is None:
        x = [max(lo for lo,_ in intervals)]*3
        weight = sp.S.Half
    else:
        i, middle, j = order
        assert middle == 2
        x = [None]*3
        x[i], x[j] = intervals[i][0], intervals[j][1]
        assert x[i] < x[j]
        mid = (x[i]+x[j])/2
        l, u = intervals[2]
        x[2] = max(l, min(u, mid))
        assert x[i] < x[2] < x[j]
        weight = sp.simplify((x[2]-x[0])/(x[1]-x[0]))  # fraction supplied by window 2
    counts = []
    for box, ratio in zip(boxes, x):
        y = sp.simplify(alpha+beta*ratio)
        (al, au), (bl, bu), (cl, cu) = box
        a = sp.simplify(max(al, bl/ratio, cl/y))
        row = (a, sp.simplify(a*ratio), sp.simplify(a*y))
        assert all(low <= val <= high for val, (low, high) in zip(row, box))
        counts.append(row)
    assert 0 < weight < 1
    r1 = sp.simplify((1-weight)*counts[2][0]/counts[0][0])
    r2 = sp.simplify(weight*counts[2][0]/counts[1][0])
    for u,v,w in zip(*counts):
        assert sp.simplify(r1*u+r2*v-w)==0
    return alpha, beta, counts, r1, r2


def solve(boxes, relaxed=False):
    """Check both orders and the common-point branch using exact inequalities."""
    for order in ((0,2,1), (1,2,0), None):
        result = calibration(boxes, order, relaxed)
        if result is not None:
            return (order, result) if relaxed else (order, recover(boxes, order, *result))
    return None


def uniform_boxes(columns, q):
    """q=exp(2 epsilon), so each count has factor range [1/sqrt(q),sqrt(q)]."""
    q = sp.sympify(q)
    assert q >= 1
    root = sp.sqrt(q)
    return [tuple((sp.sympify(v)/root, sp.sympify(v)*root) for v in row)
            for row in columns]

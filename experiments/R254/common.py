"""Validated (interval) Taylor integration of the balance equation.

    y' = -q/r**2,   q' = r**2 f(y),   y(0)=1, q(0)=0.

This evaluates the constants that the differential equation defines. Every
number carries a proven enclosure (interval arithmetic plus a Lagrange
remainder over a verified a priori box). No physics is simulated.

Kinds: ('poly', n) with integer n: f=y**n.  ('half',): f=y**1.5.
       ('chand', a): f=(y**2-a)**1.5, a=1/y_c**2 (massive electron gas).
"""
from fractions import Fraction
from mpmath import iv, mp, mpf

iv.dps = 40
mp.dps = 40
K = 14


def I(x):
    if isinstance(x, Fraction):
        return iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return iv.mpf(x)


def hull(a, b):
    return iv.mpf([min(a.a, b.a), max(a.b, b.b)])


def f_value(kind, y):
    if kind[0] == 'poly':
        return y ** kind[1]
    u = y if kind[0] == 'half' else y * y - I(kind[1])
    if not u.a > 0:
        raise ValueError('argument of the power is not certainly positive')
    return u * iv.sqrt(u)


def mul(a, b, k):
    return sum((a[j] * b[k - j] for j in range(k + 1)), I(0))


def coefficients(kind, r0, y0, q0, order):
    """Taylor coefficients at r0 (r0 may be an interval box)."""
    y, q = [y0], [q0]
    w = [(-1) ** k * (k + 1) / r0 ** (k + 2) for k in range(order + 1)]   # 1/r^2
    rr = [r0 * r0, 2 * r0, I(1)] + [I(0)] * order                       # r^2
    y2, u, p = [], [], []
    for k in range(order):
        if kind[0] == 'poly':
            y2.append(mul(y, y, k))
            n = kind[1]
            if n == 3:
                p.append(mul(y2, y, k))
            elif n == 5:
                u.append(mul(y2, y2, k))
                p.append(mul(u, y, k))
            else:
                raise ValueError(n)
        else:
            if kind[0] == 'half':
                u.append(y[k])
            else:
                u.append(mul(y, y, k) - (I(kind[1]) if k == 0 else I(0)))
            if k == 0:
                p.append(f_value(kind, y0))
            else:
                s = sum(((I(Fraction(5, 2)) * j - k) * u[j] * p[k - j]
                         for j in range(1, k + 1)), I(0))
                p.append(s / (k * u[0]))
        y.append(-mul(q, w, k) / (k + 1))
        q.append(mul(rr, p, k) / (k + 1))
    return y, q


def step(kind, r, h, y0, q0):
    """Enclosure at r+h from the box (y0,q0) at r; also the box over [r,r+h]."""
    R = iv.mpf([r, r + h])
    H = iv.mpf([0, h])
    dy, dq = -q0 / R ** 2, R ** 2 * f_value(kind, y0)
    # generous trial box, then verified by one Picard step
    sym = iv.mpf([-1, 1])
    margin = I(Fraction(1, 20))
    by = y0 + H * sym * (2 * abs(dy) + margin)
    bq = q0 + H * sym * (2 * abs(dq) + margin * r * r)
    ny = y0 + H * (-bq / R ** 2)
    nq = q0 + H * (R ** 2 * f_value(kind, by))
    if not (ny.a >= by.a and ny.b <= by.b and nq.a >= bq.a and nq.b <= bq.b):
        raise ValueError('a priori box not verified')
    by, bq = ny, nq
    y, q = coefficients(kind, iv.mpf(r), y0, q0, K)
    ry, rq = coefficients(kind, R, by, bq, K)
    hh = iv.mpf(h)
    ye = sum((y[k] * hh ** k for k in range(K)), I(0)) + ry[K] * hh ** K
    qe = sum((q[k] * hh ** k for k in range(K)), I(0)) + rq[K] * hh ** K
    return ye, qe


def start(kind, r0):
    """Proven box at small r0: f increases with y and y decreases with r,
    so f(y(r0)) r^3/3 <= q <= f(1) r^3/3."""
    R = iv.mpf(r0)
    f1 = f_value(kind, I(1))
    ylow = 1 - f1 * R ** 2 / 6
    flow = f_value(kind, ylow)
    y = iv.mpf([ylow.a, 1])
    q = iv.mpf([(flow * R ** 3 / 3).a, (f1 * R ** 3 / 3).b])
    return y, q


def solve(kind, hmax='0.1', tail='0.002'):
    """Return (radius, q at the surface) as intervals."""
    r = mpf(1) / 10 ** 6
    y, q = start(kind, r)
    hmax, tail = mpf(hmax), mpf(tail)
    edge = iv.sqrt(I(kind[1])) if kind[0] == 'chand' else I(0)
    h = r / 4
    while True:
        h = min(hmax, r / 8, 2 * h)
        while True:
            try:
                ny, nq = step(kind, r, h, y, q)
                if kind[0] != 'poly' and not (ny - edge).a > 0:
                    raise ValueError('passed the surface')
                if kind[0] != 'poly':
                    # keep the step inside the radius of convergence near the edge
                    if (ny - edge).a < (y - edge).b / 2 and h > mpf(1) / 2000:
                        raise ValueError('step too long')
                break
            except ValueError:
                h = h / 2
                if h < mpf(1) / 10 ** 8:
                    raise
        if kind[0] == 'poly':
            if not ny.a > 0:
                return finish_poly(kind, r, h, y, q)
        r, y, q = r + h, ny, nq
        if kind[0] != 'poly' and (y - edge).b < tail:
            return finish_tail(kind, r, y, q, edge)


def finish_poly(kind, r, h, y, q):
    lo, hi = mpf(0), h
    for _ in range(60):
        m = (lo + hi) / 2
        ym, _q = step(kind, r, m, y, q)
        if ym.a > 0:
            lo = m
        elif ym.b < 0:
            hi = m
        else:
            break
    ya, qa = step(kind, r, lo, y, q) if lo > 0 else (y, q)
    yb, qb = step(kind, r, hi, y, q)
    assert ya.a > 0 and yb.b < 0
    R = iv.mpf([r + lo, r + hi])
    ra, rb = iv.mpf(r + lo), iv.mpf(r + hi)
    qmax = qa + (rb - ra) * rb ** 2 * ya ** kind[1]
    return R, iv.mpf([qa.a, qmax.b])


def finish_tail(kind, r, y, q, edge):
    """Outer layer: q' >= 0 and y falls by (y-edge) at the surface."""
    r0 = iv.mpf(r)
    gap = y - edge
    fy = f_value(kind, y)
    rup = 1 / (1 / r0 - gap / q)            # using q(r) >= q0
    assert rup.a > 0
    qmax = q + fy * (iv.mpf(rup.b) ** 3 - r0 ** 3) / 3
    R = 1 / (1 / r0 - gap / iv.mpf([q.a, qmax.b]))
    return R, iv.mpf([q.a, qmax.b])


def show(x, n=12):
    return f'[{mp.nstr(mpf(x.a), n)}, {mp.nstr(mpf(x.b), n)}]'

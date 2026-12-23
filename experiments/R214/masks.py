"""Exact positive-piece model for three gated recordings and their union."""
from fractions import Fraction as Q
from itertools import combinations


def masks(k):
    if k not in (2, 3):
        raise ValueError("Expected pairs or a triple")
    return [(0,), (1,), (2,), *combinations(range(3), k)]


def positive(values, n):
    values = tuple(map(Q, values))
    if len(values) != n or min(values) <= 0:
        raise ValueError(f"Expected {n} positive entries")
    return values


def cap(x, k):
    return sum(sorted(x, reverse=True)[:k])


def bounds(x, k):
    """Both limits are open, including ties in the window ratios."""
    masks(k)
    x = positive(x, 3)
    return 1 / cap([1 / t for t in x], k), cap(x, k)


def projected_fit(boxes, union, k):
    """Independent projected B/A intervals, including both endpoints."""
    local = [positive(b, 2) for b in boxes]
    low, high = positive(union, 2)
    if len(local) != 3 or low > high or any(a > b for a, b in local):
        raise ValueError("Expected three local intervals and ordered endpoints")
    left, right = zip(*local)
    return high > bounds(left, k)[0] and low < bounds(right, k)[1]


def contact(x, u, k):
    """Fit iff K>=1 and K exceeds this value on the nominal-line family."""
    u, = positive([u], 1)
    lo, hi = bounds(x, k)
    return max(lo / u, u / hi)


def construct(x, u, k):
    """Return corrected (A,B) per piece or None. Union A is free."""
    x = positive(x, 3)
    u, = positive([u], 1)
    atoms = masks(k)
    lo, hi = bounds(x, k)
    if not lo < u < hi:
        return None
    if min(x) == max(x) == u:
        return [(Q(1), u)] * len(atoms)
    if u <= min(x):
        swapped = construct([1 / t for t in x], 1 / u, k)
        return [(b, a) for a, b in swapped]

    # Assign one corrected A cycle per atom. Raise one weight until the
    # excess of summed local B over union B equals delta > 0 exactly.
    slopes = [sum(x[i] for i in atom) - u for atom in atoms]
    delta = min(x)
    change = delta - sum(slopes)
    a = [Q(1)] * len(atoms)
    pivot = max(slopes) if change >= 0 else min(slopes)
    a[slopes.index(pivot)] += change / pivot
    # Shared B is counted k-1 extra times. Spread it evenly.
    shared = delta / ((k - 1) * (len(atoms) - 3))
    b = [shared] * len(atoms)
    for i in range(3):
        local = sum(t for t, atom in zip(a, atoms) if i in atom)
        b[i] = x[i] * local - sum(t for t, atom in zip(b[3:], atoms[3:]) if i in atom)
    return list(zip(a, b))


def recover(columns, alpha, beta, k):
    """Return disjoint corrected pairs and gains for exact (A,B,C) columns."""
    alpha, beta = positive((alpha, beta), 2)
    obs = [positive(col, 3) for col in columns]
    if len(obs) != 4:
        raise ValueError("Expected three windows and one union")
    if any(c != alpha * a + beta * b for a, b, c in obs):
        return None
    ratios = [b / a for a, b, _ in obs]
    parts = construct(ratios[:3], ratios[3], k)
    if parts is None:
        return None
    atoms = masks(k)
    gains = [col[0] / sum(pair[0] for pair, atom in zip(parts, atoms)
                          if i == 3 or i in atom) for i, col in enumerate(obs)]
    return parts, gains

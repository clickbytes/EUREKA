"""R577. Evaluate one calibrated five-row alternation certificate from stdin."""
import sys
from fractions import Fraction
from itertools import combinations


def read_levels(lines):
    rows = []
    for line in lines:
        if not line.strip():
            continue
        time, level, error = map(Fraction, line.split())
        if rows and time <= rows[-1][0]:
            raise ValueError("use strictly increasing effective proper times")
        if error < 0:
            raise ValueError("each absolute error radius must be nonnegative")
        rows.append((time, level, error))
    if len(rows) != 5:
        raise ValueError("supply exactly five rows of time, log level and absolute error")
    return rows


def fit(rows, orientation):
    """Return the common signed margin, one limiting triple and its optimal line."""
    signs = [orientation * (-1)**i for i in range(5)]
    times, levels, errors = zip(*rows)
    margins = {}
    for i, j, k in combinations(range(5), 3):
        if signs[i] != signs[k] or signs[i] == signs[j]:
            continue
        r = (times[j] - times[i]) / (times[k] - times[i])
        difference = (1-r)*levels[i] + r*levels[k] - levels[j]
        cost = (1-r)*errors[i] + errors[j] + r*errors[k]
        margins[i, j, k] = (signs[i]*difference - cost) / 2

    triple = min(margins, key=margins.get)
    margin = margins[triple]
    i, _, k = triple
    left = levels[i] - signs[i]*(errors[i] + margin)
    right = levels[k] - signs[k]*(errors[k] + margin)
    slope = (right - left) / (times[k] - times[i])
    intercept = left - slope*times[i]
    achieved = min(sign * (level - intercept - slope*time) - error
                   for sign, (time, level, error) in zip(signs, rows))
    if achieved != margin:
        raise ArithmeticError("the witness line disagrees with the triple bound")
    return margin, triple, intercept, slope


if __name__ == "__main__":
    try:
        record = read_levels(sys.stdin)
    except (ValueError, ZeroDivisionError) as exc:
        sys.exit(f"Input error: {exc}")
    best = None
    for direction in (1, -1):
        m, triple, zero, drift = fit(record, direction)
        best = m if best is None else max(best, m)
        print(f"orientation {direction:+d}, margin {m}, triple {triple}, zero {zero}, slope {drift}")
    print("STRICT ALTERNATION" if best > 0 else "INCONCLUSIVE")

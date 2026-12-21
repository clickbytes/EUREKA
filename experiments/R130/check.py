"""Exact rational controls for the R130 process-clock network model."""

from fractions import Fraction as F

import sympy as s


def readings(shares, totals, proper):
    return [[b * t + (1 - b) * tau for t, tau in zip(totals, proper)]
            for b in shares]


def differences(c):
    return [[c[i][j] - c[0][j] for j in range(len(c[0]))]
            for i in range(1, len(c))]


def is_complete_positive(c):
    return bool(c) and bool(c[0]) and all(
        len(row) == len(c[0]) and all(x is not None and x > 0 for x in row)
        for row in c
    )


def feasible(c):
    """Feasibility for complete positive exact records, with no time inputs."""
    if not is_complete_positive(c):
        return False
    x = differences(c)
    if not x or s.Matrix(x).rank() == 0:
        return True
    matrix = s.Matrix(x)
    if matrix.rank() != 1:
        return False
    pivot_row, pivot_col = next((i, j) for i in range(matrix.rows)
                                for j in range(matrix.cols) if matrix[i, j] != 0)
    pivot = matrix[pivot_row, pivot_col]
    for j in range(matrix.cols):
        ratio = matrix[pivot_row, j] / pivot
        if ratio < 0 or any(matrix[i, j] != matrix[i, pivot_col] * ratio
                            for i in range(matrix.rows)):
            return False
    return True


def normalized_geometry(c):
    x = differences(c)
    if not x or not any(value != 0 for row in x for value in row):
        return None
    matrix = s.Matrix(x)
    col = next(j for j in range(matrix.cols)
               if any(matrix[i, j] != 0 for i in range(matrix.rows)))
    values = [s.Integer(0)] + [matrix[i, col] for i in range(matrix.rows)]
    lo, hi = min(values), max(values)
    return tuple(s.simplify((v - lo) / (hi - lo)) for v in values)


def gauge(shares, totals, proper, alpha, beta):
    gaps = [t - tau for t, tau in zip(totals, proper)]
    b2 = [alpha * b + beta for b in shares]
    d2 = [d / alpha for d in gaps]
    tau2 = [tau - beta * d / alpha for tau, d in zip(proper, gaps)]
    total2 = [tau + d for tau, d in zip(tau2, d2)]
    return b2, total2, tau2


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# Rational base record: three clocks and two complete trips, all in seconds.
shares = [F(1, 4), F(1, 2), F(3, 4)]
totals = [F(10), F(14)]
proper = [F(8), F(10)]
c = readings(shares, totals, proper)
require(c == [[F(17, 2), F(11)], [F(9), F(12)], [F(19, 2), F(13)]],
        "base integrated readings")
require(feasible(c), "base matrix feasible")
require(s.Matrix(differences(c)).rank() == 1, "differenced matrix rank one")
require(normalized_geometry(c) == (0, F(1, 2), 1), "relative share geometry")

# Exact affine gauge: preserves every reading while keeping all shares/times valid.
alt_shares, alt_totals, alt_proper = gauge(
    shares, totals, proper, F(1, 2), F(1, 4)
)
require(alt_shares == [F(3, 8), F(1, 2), F(5, 8)], "one calibrated share preserved")
require(alt_totals == [F(11), F(16)] and alt_proper == [F(7), F(8)],
        "transformed trip times remain positive")
require(readings(alt_shares, alt_totals, alt_proper) == c,
        "affine gauge preserves full record")
require(all(0 <= b <= 1 for b in alt_shares), "share bounds")
require(all(t >= tau > 0 for t, tau in zip(alt_totals, alt_proper)),
        "time reality constraints")

# One known share leaves scale free; two distinct known shares fix affine gauge.
require(alt_shares[1] == shares[1], "single calibrated share survives nontrivial gauge")
alpha = (shares[2] - shares[0]) / (F(1) - F(0))
beta = shares[0] - alpha * F(0)
require((alpha, beta) == (F(1, 2), F(1, 4)), "two anchor positions recover affine map")
require((alpha, beta) != (F(1), F(0)), "unanchored scale and offset are nontrivial")
# The two anchored observed shares force alpha=1,beta=0 for any admissible gauge.
alpha_s, beta_s = s.symbols("alpha_s beta_s")
anchor_solution = s.solve(
    [alpha_s * s.Rational(1, 4) + beta_s - s.Rational(1, 4),
     alpha_s * s.Rational(3, 4) + beta_s - s.Rational(3, 4)],
    [alpha_s, beta_s], dict=True,
)
require(anchor_solution == [{alpha_s: 1, beta_s: 0}],
        "two distinct calibrated shares fix gauge")
recovered_gaps = [(c[2][j] - c[0][j]) / (F(3, 4) - F(1, 4))
                  for j in range(len(c[0]))]
recovered_proper = [c[0][j] - F(1, 4) * recovered_gaps[j]
                    for j in range(len(c[0]))]
recovered_totals = [recovered_proper[j] + recovered_gaps[j]
                    for j in range(len(c[0]))]
require(recovered_gaps == [F(2), F(4)]
        and recovered_proper == [F(8), F(10)]
        and recovered_totals == [F(10), F(14)],
        "two calibrated shares reconstruct trip times")

# A single fully calibrated nonzero-gap trip fixes both gauge parameters too.
known_tau, known_total = proper[0], totals[0]
known_gap = known_total - known_tau
require(known_gap > 0, "anchor trip has nonzero gap")
require((known_tau - alt_proper[0], known_total - alt_totals[0]) == (1, -1),
        "alternative gauge violates the full trip anchor")

# Degenerate cases: equal rows, equal times, and identical trip gaps.
equal_rows = readings([F(1, 3), F(1, 3), F(1, 3)], totals, proper)
require(all(row == equal_rows[0] for row in equal_rows), "equal shares give equal rows")
zero_gap = readings([F(0), F(1, 2), F(1)], [F(7), F(9)], [F(7), F(9)])
require(all(row == zero_gap[0] for row in zero_gap), "T=tau hides every share")
equal_gap = readings(shares, [F(10), F(12)], [F(8), F(10)])
require(differences(equal_gap)[0] == [F(1, 2), F(1, 2)],
        "equal positive gaps repeat columns without erasing share order")

# Row/column permutations preserve feasibility and permute the geometry.
permuted = [c[2], c[0], c[1]]
permuted = [[row[1], row[0]] for row in permuted]
require(feasible(permuted), "permutation preserves feasibility")
require(normalized_geometry(permuted) == (1, 0, F(1, 2)),
        "row permutation moves share geometry with its clocks")

# Exact negative controls: rank-two differences, sign reversal, and missing cell.
rank_two = [[F(1), F(1)], [F(2), F(1)], [F(1), F(2)]]
require(s.Matrix(differences(rank_two)).rank() == 2, "rank-two witness")
require(not feasible(rank_two), "rank-two record rejected")
reversal = [[F(1), F(2)], [F(2), F(1)]]
require(s.Matrix(differences(reversal)).rank() == 1, "reversal is rank one")
require(not feasible(reversal), "sign-changing gap direction rejected")
missing = [[F(1), None], [F(2), F(3)]]
require(not feasible(missing), "incomplete trip network rejected")
nonpositive = [[F(0), F(1)], [F(0), F(2)]]
require(not feasible(nonpositive), "nonpositive observed duration rejected")

# Symbolic gauge identity for all rows/trips, before endpoint restrictions.
a, z, t, tau = s.symbols("a z t tau", positive=True)
bb, alpha_s, beta_s = s.symbols("b alpha beta", real=True)
d = t - tau
bprime = alpha_s * bb + beta_s
dprime = d / alpha_s
tauprime = tau - beta_s * d / alpha_s
require(s.simplify(tauprime + bprime * dprime - (tau + bb * d)) == 0,
        "symbolic affine gauge identity")
require(s.simplify((tauprime + dprime) - (tau + d)
                    - ((1 - beta_s) * d / alpha_s - d)) == 0,
        "symbolic total-time transformation")

print("PASS integrated model, rank-one sufficiency, affine gauge and calibrated anchors")
print("PASS equal-row/equal-time cases, positive-time restrictions, permutations and infeasibility controls")

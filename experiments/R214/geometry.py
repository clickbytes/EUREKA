"""Exact incidence witnesses for R214 F05 (no physical simulation)."""
from fractions import Fraction


def gated_slots(sequence):
    """Return exact per-window durations from a sequence of membership masks."""
    totals = {1: Fraction(0), 2: Fraction(0), 3: Fraction(0)}
    for mask in sequence:
        assert mask in (1, 2, 3, 12, 13, 23, 123)
        duration = Fraction(1)
        for i in totals:
            if str(i) in str(mask):
                totals[i] += duration
    return totals


def vector_add(*vectors):
    return tuple(sum((v[k] for v in vectors), Fraction(0)) for k in range(2))


def scale(v, n):
    return tuple(n * x for x in v)


# Pair-only arm: each named piece has strictly positive duration and no 123.
pair_masks = (1, 12, 2, 23, 3, 13)
assert gated_slots(pair_masks) == {1: Fraction(3), 2: Fraction(3), 3: Fraction(3)}
assert 123 not in pair_masks

# Common arm: three exclusives and one all-common piece.
common_masks = (1, 123, 2, 3)
assert gated_slots(common_masks) == {1: Fraction(2), 2: Fraction(2), 3: Fraction(2)}

# Exact rational common-arm action example, with equal known column gains.
E1 = E2 = E3 = (Fraction(1), Fraction(1))
I = (Fraction(1), Fraction(4))
W1 = vector_add(E1, I)
W2 = vector_add(E2, I)
W3 = vector_add(E3, I)
U = vector_add(E1, E2, E3, I)
assert W1 == W2 == W3 == (Fraction(2), Fraction(5))
assert U == (Fraction(4), Fraction(7))
assert Fraction(W1[1], W1[0]) == Fraction(5, 2)
assert Fraction(U[1], U[0]) == Fraction(7, 4)
assert Fraction(I[1], I[0]) == 4
assert vector_add(W1, W2, W3) == vector_add(U, scale(I, 2))

if __name__ == "__main__":
    print("R214 F05 exact gated incidence witnesses: PASS")


def components(masks):
    # Consecutive half-open unit slots. A component starts on each rising edge.
    return tuple(sum(str(i) in str(m) and (j == 0 or str(i) not in str(masks[j-1]))
                     for j, m in enumerate(masks)) for i in (1, 2, 3))


assert components(pair_masks) == (2, 1, 1)
assert components(common_masks) == (1, 1, 2)
print("PASS one interrupted recording suffices in each arm")

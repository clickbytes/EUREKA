"""R201/F01. Exact finite controls for the compact-image proof and scalar offsets."""
from fractions import Fraction as Q
from itertools import product


# A compact finite joint image. A repeated record is allowed if the target agrees.
def separation(image, eta):
    return min((abs(r - s) for (r, y), (s, z) in product(image, repeat=2)
                if abs(y - z) >= eta), default=None)


image = [(0, 0), (0, 0), (Q(1, 3), 1), (1, 2)]
assert separation(image, 1) == Q(1, 3)
assert separation(image, 2) == 1
assert separation(image, 3) is None
assert separation(image + [(0, 1)], 1) == 0  # exact-fibre condition violated
print("R201/F01 compact image controls and failure of exactness PASS")


# A shift difference h in [-2B,2B] must satisfy -delta <= gap_i + h <= delta
# simultaneously in every coordinate. Test by exact interval intersection.
def possible(gaps, bound, delta):
    lower = max([-2 * bound] + [-delta - gap for gap in gaps])
    upper = min([2 * bound] + [delta - gap for gap in gaps])
    return lower <= upper


half = Q(1, 2)
for gap, bound, delta in product((-2, -1, 0, half, 1, 2), (0, half, 1), (0, half, 1)):
    assert possible([gap], bound, delta) == (abs(gap) <= delta + 2 * bound)
assert possible([1], half, 0)
assert possible([1, 1], half, 0)
assert not possible([1, -1], half, 0)
assert possible([1, -1], half, 1)
print("R201/F01 scalar contact and vector obstruction in sup norm PASS")

"""Independent exact checks for the R270 review. No import of the author's code."""
from fractions import Fraction as Q
from itertools import permutations, product


def active(E, p, n=1, sector=None):
    """True if n copies hold a state above a strictly emptier one (same sector)."""
    seen = {}
    for s in product(range(len(E)), repeat=n):
        w, e = Q(1), 0
        for i in s:
            w *= p[i]
            e += E[i]
        lab = None if sector is None else sector(s)
        lo, hi = seen.setdefault(lab, {}).get(e, (w, w))
        seen[lab][e] = (min(lo, w), max(hi, w))
    for levels in seen.values():
        floor = None                       # smallest weight at strictly lower energy
        for e in sorted(levels):
            lo, hi = levels[e]
            if floor is not None and hi > floor:
                return True
            floor = lo if floor is None else min(floor, lo)
    return False


# 1. One copy: swaps give work iff the ordering fails; degenerate levels stay free.
for E in [(0, 0, 1), (0, 1, 1), (0, 1, 2, 2)]:
    for w in product(range(3), repeat=len(E)):
        if not sum(w):
            continue
        p = [Q(x, sum(w)) for x in w]
        base = sum(a * b for a, b in zip(E, p))
        gain = max(base - sum(a * b for a, b in zip(E, q)) for q in permutations(p))
        assert (gain > 0) == active(E, p)
assert not active((0, 1, 1), (Q(1, 2), Q(3, 10), Q(1, 5)))      # unequal inside a level

# 2. Many copies.
E3, p431 = (0, 1, 2), (Q(1, 2), Q(3, 8), Q(1, 8))
assert not active(E3, p431, 1) and not active(E3, p431, 2) and active(E3, p431, 3)
assert any(active((0, 1, 1), (Q(1, 2), Q(3, 10), Q(1, 5)), n) for n in range(2, 8))
assert any(active((0, 1, 3), (Q(2, 3), Q(1, 3), Q(0)), n) for n in range(2, 7))
assert all(not active((0, 0, 1), (Q(2, 3), Q(1, 3), Q(0)), n) for n in range(1, 8))
assert all(not active((0, 0), (Q(4, 5), Q(1, 5)), n) for n in range(1, 8))     # one level


# 3. Two two-level systems: search the exchange of k against l excitations.
def pair_active(n, m, ga, ra, gb, rb):
    """Excited/ground weight ratios ra, rb; gaps ga, gb."""
    for k in range(-n, n + 1):
        for l in range(-m, m + 1):
            if k * ga > l * gb and ra**k > rb**l:
                return True
    return False


A, B = (1, Q(1, 3)), (2, Q(1, 8))
assert pair_active(19, 10, *A, *B)
assert not pair_active(18, 10, *A, *B) and not pair_active(19, 9, *A, *B)
assert not pair_active(18, 60, *A, *B) and not pair_active(60, 9, *A, *B)
# For every N there is an unequal pair that passes N copies each (used in finding 4).
for N in range(1, 9):
    ra, rb = Q(1, 2**N), Q(1, 2 ** (N + 1))
    assert not pair_active(N, N, 1, ra, 1, rb)
    assert pair_active(N + 2, N + 1, 1, ra, 1, rb)
# Ground-confined two-level system with a warm one: work, so no mixed case.
pa, pb = (Q(1), Q(0)), (Q(2, 3), Q(1, 3))          # gaps 3 and 2
low, high = pa[1] * pb[0] ** 2, pa[0] * pb[1] ** 2   # energies 3 and 4
assert 3 < 2 * 2 and high > low


# 4. Phase space in two disjoint pieces (a fixed label). Each label word of n
# copies is invariant under flows. Levels 0,1,2 stand for equal-area shells.
E = (0, 1, 2, 0, 1, 2)
c = (Q(3, 4), Q(1, 4))
g = (Q(4, 7), Q(2, 7), Q(1, 7))
p = tuple(ci * gi for ci in c for gi in g)
for n in range(1, 5):
    assert not active(E, p, n, sector=lambda s: tuple(i // 3 for i in s))
assert active(E, p, 1)                       # all exchanges: work, so not thermal

# 5. N = H: operations keeping H change no energy, whatever the state is.
assert not active((0, 1, 2), (Q(1, 8), Q(3, 8), Q(1, 2)), 3, sector=lambda s: sum(s))

# 6. Normal hydrogen, per state: rotor energies J(J+1) = 0, 2, 6 (J = 0, 1, 2).
x = Q(3, 4)
p0, p1 = 1 - x, x / 9
# J = 2 at 20 K is p0*exp(-25.5); any value in (0, p0/10**10) gives the same verdict.
for p2 in (p0 / 10**11, p0 / 10**12, Q(0)):
    assert p0 > p1 > p2                                    # one molecule: passive
    assert p1**4 > p2 * p0**3 and 4 * 2 > 1 * 6            # four molecules: not
# With the measured-order gaps 170.5 K and 509.9 K three molecules suffice.
assert 3 * Q(1705, 10) > Q(5099, 10) and p1**3 > (p0 / 10**11) * p0**2

# Negative control: a thermal three-level state is never active here.
assert all(not active(E3, g, n) for n in range(1, 8))
# Second round (2026-12-24).
# Split classical row: identical pieces with weights 3/4, 1/4 are safe for every
# label word at beta = 0 as well; equal weights (control) are safe under all maps.
assert not active(E, tuple(ci * gi for ci in (Q(1, 2), Q(1, 2)) for gi in g), 3)
# A joined energy that keeps additivity among copies of each kind:
# H = sum H_A + (beta_B / beta_A) sum H_B. Equal gaps, ratios 2**-3 and 2**-4.
for n, m in product(range(1, 7), repeat=2):
    states = [(k + Q(4, 3) * l, Q(1, 8) ** k * Q(1, 16) ** l)
              for k in range(n + 1) for l in range(m + 1)]
    assert not any(e < f and x < y for e, x in states for f, y in states)
assert pair_active(5, 4, 1, Q(1, 8), 1, Q(1, 16))        # plain added energies: work

# H2 rotor gaps from the NIST WebBook constants (cm^-1), c2 = h c / k in cm K.
B0, De, c2 = Q(593362, 10000), Q(471, 10000), Q(1438777, 1000000)
gap1, gap2 = c2 * (2 * B0 - 4 * De), c2 * (6 * B0 - 36 * De)
assert Q(1704, 10) < gap1 < Q(1706, 10) and Q(5097, 10) < gap2 < Q(5099, 10)
assert 3 * gap1 > gap2 > 2 * gap1                        # three molecules, not two

print("PASS R270 review")

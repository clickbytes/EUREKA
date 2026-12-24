"""R270/F05: exits (a second conserved quantity) and the hydrogen numbers."""
from fractions import Fraction as Q
from itertools import product
from math import log

E, N, p = (0, 1, 2), (0, 1, 0), (Q(4, 8), Q(3, 8), Q(1, 8))
# p is exactly proportional to (1/2)**E * (3/2)**N: a generalised Gibbs state.
raw = [Q(1, 2) ** e * Q(3, 2) ** n for e, n in zip(E, N)]
assert tuple(x / sum(raw) for x in raw) == p
# Under operations that keep total N, copies stay passive.
for n in range(1, 8):
    sectors = {}
    for s in product(range(3), repeat=n):
        w = Q(1)
        for i in s:
            w *= p[i]
        sectors.setdefault(sum(N[i] for i in s), {}).setdefault(sum(s), []).append(w)
    for by in sectors.values():
        lv = sorted(by)
        assert all(min(by[x]) >= max(by[y]) for x, y in zip(lv, lv[1:]))
# The work swap of three copies changes total N, so it is forbidden there.
assert sum(N[i] for i in (0, 0, 2)) == 0 and sum(N[i] for i in (1, 1, 1)) == 3

# Fluctuations: a swap on a thermal two-level state gives work in some runs.
t = (Q(3, 4), Q(1, 4))
assert t[1] > 0 and t[1] * 1 + t[0] * (-1) < 0

# Normal hydrogen, per state: ortho J=1 (9 states) over para J=0 (1 state).


def ratio(x):
    return (x / 9) / (1 - x)


assert ratio(Q(3, 4)) == Q(1, 3)
gap_K = 15.0 / 8.617333262e-2                    # 15 meV quoted by the source
T10 = gap_K / log(3)
assert 158 < T10 < 159
assert ratio(Q(14, 10000)) < Q(1, 5000)          # equilibrium fraction 0.0014 at 20 K
assert abs(gap_K / -log(float(ratio(Q(14, 10000)))) - 20) < 0.5
for x, lo, hi in ((0.72, 138, 140), (0.27, 54, 55), (0.30, 57, 58)):
    assert lo < gap_K / -log((x / 9) / (1 - x)) < hi
assert 155 < 170.5 / log(3) < 156                # same with the textbook gap, from memory
# Control: the ratio is not the thermal ratio at 20 K.
assert float(ratio(Q(3, 4))) > 1000 * 2.718281828 ** (-gap_K / 20)


# Normal hydrogen per state, rotor energies in units of the J=0 to 1 gap: 0, 1, 3.
# J = 2 is taken at the 20 K para equilibrium (assumed, not measured).
p0, p1 = 0.25, 0.75 / 9
p2 = p0 * 2.718281828 ** (-3 * gap_K / 20)
assert p0 > p1 > p2                                   # one molecule: passive
B0, De, hc_k = 59.3362, 0.0471, 1.438776877      # cm^-1, cm^-1, cm K (NIST constants)
e1, e2 = (hc_k * (B0 * J * (J + 1) - De * (J * (J + 1)) ** 2) for J in (1, 2))
assert abs(e1 - 170.5) < 0.05 and abs(e2 - 509.8) < 0.05
assert 3 * e1 > e2 and p1**3 > p2 * p0**2       # |111> above |200>, and fuller
assert 4 * 2 > 1 * 6 and p1**4 > p2 * p0**3           # rigid rotor 0, 2, 6
assert not (2 * e1 > e2)                        # two molecules: |11> lies below |20>
print("PASS F05")

"""E-014. Rational layer checks and outward rounding of stored endpoints."""
from fractions import Fraction as Q
from pathlib import Path
import re


def bands(low, high):
    lo = [max(low[i:]) for i in range(len(low))]
    hi = [min(high[:i+1]) for i in range(len(high))]
    if any(x > y for x, y in zip(lo, hi)):
        return None
    return lo, hi


# Each adjacent pair fits separately but all three cannot be nonincreasing.
assert bands([1, 0, 2], [1, 2, 2]) is None
lo, hi = bands([3, 1, 0], [4, 3, 1])
# Right weights (1,16) at radii (0,1,2). Shared node tightens the upper sum.
assert (hi[0]-lo[1]) + 16*(hi[1]-lo[2]) == 51
assert hi[0] + 15*hi[1] - 16*lo[2] == 49
assert (4-3) + 16*(3-0) == 49

# Constant-density interior. G=c=1, use 8*pi*P and 8*pi*epsilon=3.
# m=r^3/2, surface sqrt(1-R^2)=12/13.
r = [Q(0), Q(7, 25), Q(5, 13)]
z = [Q(1), Q(24, 25), Q(12, 13)]
assert all(x*x+y*y == 1 for x, y in zip(r, z))
P = [3*(y-z[-1])/(3*z[-1]-y) for y in z]
assert P[0] > P[1] > P[2] == 0
M = r[-1]**3/2
assert sum((y**3-x**3)/2 for x, y in zip(r, r[1:])) == M
for width in (0, Q(1, 500)):
    lo, hi = bands([p*(1-width) for p in P], [p*(1+width) for p in P])
    upper = sum(r[i+1]**4*(hi[i]-lo[i+1]) for i in range(2))
    # The computed cap 2*sqrt(upper)/r[1] is below 1/2 on the outer cell.
    assert 16*upper < r[1]**2
    W = hi[1]/(3*(1-width))
    lower = r[1]**4*max(0, lo[1]-hi[2])/(2*(1+W)*(1+3*W))
    assert 0 < lower <= M*M <= upper

rows = (Path(__file__).parents[1]/"R74"/"results.txt").read_text().splitlines()


def row(label):
    return next(line for line in rows if line.startswith(label))


def outward(label, key, digits=6):
    line = row(label)
    found = re.search(key+r"=\[([0-9.]+),([0-9.]+)\]", line)
    left, right = map(Q, found.groups())
    scale = 10**digits
    return (left*scale).__floor__(), (right*scale).__ceil__()


assert outward("T05 exact pair intervals=2048", "density") == (4238259, 4293722)
for key, expected in (("empirical", (3880244, 5420166)), ("density", (3850370, 4759697)),
                      ("certified", (3425705, 5420166))):
    assert outward("T05 intervals=128", key) == expected
guard = row("T02 exact intervals=2048")
assert "readings=2049" in guard
fields = dict(pair.split("=") for pair in guard.split() if "=" in pair)
assert Q(fields["actual"]) < Q(fields["guard_lo"]) < Q("4.29372133948")
print("PASS F02 monotone rejection, shared nodes, exact TOV cuts, stored endpoint rounding and overlap")

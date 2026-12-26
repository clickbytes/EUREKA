"""Exact inputs for the R577 decision sheet. These are arithmetic exercises."""
from fractions import Fraction as Q
from levels import fit, read_levels

levels = read_levels(["1 9 1/10","2 8 1/4","4 16 1/2","7 17 1/3","11 28 1/5"])
assert fit(levels, 1) == (Q(127,100), (0,1,4), Q(287,50), Q(189,100))
assert fit(levels,-1) == (-Q(311,120), (1,2,3), Q(271,40), Q(107,60))
print("PASS BV3 unequal spacing, both active triples and independent reference lines")
unit = Q(1,10**35)
for sign in [1,-1]:
    small = [(t, 42-7*t+sign*unit*y, unit*e) for t,y,e in levels]
    m, triple, zero, slope = fit(small,sign)
    assert m==unit*Q(127,100) and triple==(0,1,4)
    assert zero==42+sign*unit*Q(287,50) and slope==-7+sign*unit*Q(189,100)
    tied = [(t,y,e+m) for t,y,e in small]
    assert max(fit(tied,k)[0] for k in (1,-1)) == 0
print("PASS BV4 both signs, tiny exact contrast on top of a line, equality inconclusive")
for bad in [[], ["0 .1 -1"]*5, ["1 1 1"]*5, ["z 3 2"], ["0 1/0 1"]]:
    try:
        read_levels(bad)
    except (ValueError,ZeroDivisionError):
        continue
    raise AssertionError(bad)
print("PASS BV5 missing rows, negative budgets, time ties and invalid inputs")

from fractions import Fraction

def peak(force, area, left):
    if area <= 0 or not 0 <= left <= force:
        raise ValueError("invalid plate or load")
    return 2*max(left, force-left)/area

values = [peak(Fraction(8), Fraction(2), Fraction(i)) for i in range(9)]
assert values == [8,7,6,5,4,5,6,7,8]
try:
    peak(8,2,-1)
except ValueError:
    print("PASS peak pressure in Pa", *map(int,values))
else:
    raise AssertionError("accepted tensile force")

"""R274 F05: the quoted clock limits give the stated intervals."""
from fractions import Fraction as F

value, sigma = F("1.0"), F("1.1")          # 1e-18 per year, Lange et al.
assert value - sigma < 0 < value + sigma   # compatible with zero at one sigma
assert abs(value) + 2 * sigma == F("3.2")
assert not (value - F(1, 2) < 0)           # control: a smaller error would exclude zero
print("PASS R274 F05")

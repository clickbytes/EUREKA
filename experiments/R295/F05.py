"""F05: arithmetic on quoted values."""
from fractions import Fraction as F
import math

tot = math.sqrt(58**2 + 43**2 + 30**2)
assert 78 < tot < 79 and 440 / tot > 5
assert F("0.78") / F("0.26") == 3
gap, err = 0.328 - 0.1203, math.hypot(0.013, 0.0028)
assert gap / err > 15 and gap > 0
print("PASS F05")

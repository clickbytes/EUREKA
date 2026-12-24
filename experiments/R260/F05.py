"""R260 F05: arithmetic of the quoted measurements. No new data."""
from fractions import Fraction as F

# Marti et al.: magnon power and mass
alpha, stat = F(204, 100), F(1, 100)
assert (alpha - 1)/stat > 100                 # a linear magnon is excluded
assert 3 < (alpha - 2)/stat < 5               # tension with exactly 2, stat only
m, ms, my = F(1038, 1000), F(2, 1000), F(8, 1000)
assert (m - 1)**2 > 9*(ms**2 + my**2)         # differs from the mean-field mass
# count: U(1) x SO(3) -> U(1) breaks 3 generators, one commutator pair
broken, rank = 3, 2
assert (broken - rank//2, broken - rank, rank//2) == (2, 1, 1)
# negative control: with no pairing the count would be 3
assert broken - 0 != broken - rank//2
print("ok F05")

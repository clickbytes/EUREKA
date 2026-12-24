"""F05: arithmetic on quoted measurements."""
import sympy as sp
R = sp.Rational
# Hulse-Taylor ratio 0.9983 +- 0.0016 (Weisberg and Huang)
assert abs(R(9983, 10000) - 1) < 2*R(16, 10000)
# J1738+0333 (Freire et al.), fs/s
intrinsic, gr, excess = R(-259, 10), R(-277, 10), R(20, 10)
assert abs((intrinsic - gr) - excess) <= R(3, 10)      # rounding and asymmetric errors
assert excess < R(36, 10)                              # consistent with zero
# negative controls: an exit factor does not fit the Hulse-Taylor ratio
for factor in (R(19, 24), R(1, 6), R(1, 4)):
    assert abs(R(9983, 10000)/1 - factor) > 100*R(16, 10000)
print("PASS F05")

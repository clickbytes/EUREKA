from fractions import Fraction as F

T0, z, T, dT = F(2728, 1000), F(89, 100), F(513, 100), F(6, 100)
pred = T0 * (1 + z)
assert pred == F(515592, 100000)
assert abs(T - pred) < dT                    # consistent
assert (T - T0) / dT > 39                    # unchanged temperature is rejected
assert 4 * F(15, 10**6) == F(6, 10**5)
assert abs(F(-7, 1000)) < F(27, 1000)
print('PASS F05')

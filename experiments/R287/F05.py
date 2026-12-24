from fractions import Fraction as Fr

eta0, sig = Fr(-52, 1000), Fr(66, 1000)
assert Fr(7, 10) < abs(eta0) / sig < Fr(9, 10)
assert Fr(17, 10) < Fr(98, 52) < 2
assert abs(eta0) < sig                  # consistent with 0 at one standard deviation
assert not abs(Fr(-1, 3)) < sig         # negative control: a slope of -1/3 is not
# a constant factor in eta is degenerate with a rescaling of D_L
DL, DA, Z, K = Fr(8), Fr(2), Fr(2), Fr(11, 10)
assert (K * DL) / (Z**2 * DA) / K == DL / (Z**2 * DA)
print('PASS F05')

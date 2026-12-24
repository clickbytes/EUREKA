"""R244/F05 exact checks: the anomaly against the tree value and the one-loop term."""
from sympy import Rational, pi, N
g_half = Rational(100115965218059, 10**14)
unc = Rational(13, 10**14)
alpha = 1/Rational('137.035999166')
a = g_half - 1
assert a > 10**9*unc/1   # zero anomaly is excluded by far more than 1e9 standard uncertainties
one_loop = alpha/(2*pi)
assert Rational(11614, 10**7) < N(one_loop, 30) < Rational(11615, 10**7)
assert abs(N(a - one_loop, 30)) < Rational(2, 10**6)
assert abs(N(a - one_loop, 30)) > 10**6*unc   # negative control: one loop alone is not enough
print('PASS F05')

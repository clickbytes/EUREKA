"""R261 F05: arithmetic of the quoted numbers."""
from sympy import Rational

dm = Rational(4, 10)*Rational(1, 10**18)          # GeV, PDG 2024, 95% CL
mK = Rational(498, 1000)                          # GeV, recalled
assert dm/mK < Rational(1, 10**18)
assert not dm/mK < Rational(1, 10**19)            # negative control
ratio, err = 1+Rational(3, 10**12), Rational(16, 10**12)
assert abs(ratio-1) < err
assert Rational(5000)/Rational(25, 10)/10**15 == Rational(2, 10**12)
print('PASS R261 F05')

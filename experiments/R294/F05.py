"""R294/F05: size of the Thomson and structure terms for the proton (rounded inputs)."""
from sympy import Rational as R, pi

sigma_e = R("6.6524587051e-29")          # m^2, CODATA 2022 (NIST page)
ratio = R("1836.15267")                  # m_p/m_e, from memory, rounded
sigma_p = sigma_e/ratio**2
assert R("1.97e-35") < sigma_p < R("1.98e-35")

re_e = R("2.8179e-15")                   # m, from memory, rounded
rp = re_e/ratio
assert abs(8*pi.evalf(30)*rp**2/3/sigma_p - 1) < R("1e-4")
k = R(100)/R("197.327")                  # fm^-1 at 100 MeV
total = (R("10.99") + R("3.14"))*R("1e-4")   # fm^3, arXiv:2110.15691 central values
share = k**2*total/(rp*R("1e15"))
assert R("0.2") < share < R("0.3")       # forward omega^2 term over Thomson term
assert not R("0.2") < share/100 < R("0.3")
print("PASS F05")

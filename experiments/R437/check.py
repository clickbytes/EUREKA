"""R437: arithmetic of the joint verdict on the leftover-potential lead."""
import math
yr = 3.156e7
H0 = 70e3/3.0857e22*yr                                   # per year
assert abs(H0 - 7.16e-11) < 2e-13
# clock limit on ln(v/Lambda): Yb+ E3/Cs -3.1(3.4)e-17 per year at 2 sigma, sensitivities 0.952 + 0.002 (R436)
clock = (3.1 + 2*3.4)*1e-17/(0.952 + 0.002)
assert abs(clock - 1.04e-16) < 1e-18
# drift at the free-fall ceiling (R434): x = (7/9)(delta sin theta/2) theta', theta' = sqrt(3*0.7*(1+w0)) H0
coef = 7/9*4.93e-6/2*math.sqrt(2.1)*H0
assert abs(coef - 1.99e-16) < 2e-18
assert abs((clock/coef)**2 - 0.27) < 0.01                # 1 + w0 at which the drift reaches the clock limit
# Oklo, u and d response only: |Delta ln(v/Lambda)| < 4e-9 over 1.8e9 years
oklo = 4e-9/1.8e9
assert abs(oklo - 2.2e-18) < 1e-19 and 40 < clock/oklo < 50
# without a turn R434 and its review give at most 4.0e-18 per year: improvement the clocks need
assert 25 < clock/4.0e-18 < 27
# a thorium clock with K_q = 1.19e4 (not established) would need this fractional frequency drift per year
assert abs(1.19e4*4.0e-18 - 4.8e-14) < 1e-15
# gravity (R435 and its review): M = reduced Planck mass
M, rho = 2.435e27, 2.8e-11                               # eV, eV^4
assert abs(math.log(M**4/rho) - 277) < 1.5               # charge-N term M^4 e^-S cos(N theta)
mH2 = (125e9)**2/2
eps2 = 8.9e-6*mH2
assert abs(math.sqrt(eps2) - 264e6) < 2e6
assert abs(math.log(M**2/eps2) - 87) < 1                 # charge-1 term: the premise's own coefficient
eta = rho/(eps2*(246e9)**2/2)                            # constant mismatch of copy 0, potential eta eps^2 v^2/2
assert 5e-51 < eta < 2e-50
print("PASS R437")

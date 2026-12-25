"""R452: the four limits on one light field, with the reviewed constants of R448."""
import math
H0, N2, N5, Om = 7.16e-11, 2.5e-12, 1.04e-16, 0.7
C = lambda c, fE=0.081: H0*math.sqrt(3*N2/(2*abs(c + fE)))
assert abs(C(2/7) - 2.29e-16) < 2e-18 and abs(C(0) - 4.87e-16) < 3e-18 and abs(C(-1) - 1.45e-16) < 2e-18
ceil = lambda c, w1: C(c)*math.sqrt(Om*w1)                 # per year, field is the dark energy
assert abs(ceil(2/7, 0.1) - 6.1e-17) < 2e-18 and abs(ceil(2/7, 0.01) - 1.9e-17) < 1e-18
thr = lambda c: (N5/C(c))**2/Om                            # 1 + w0 at which N5 meets the ceiling
assert abs(thr(2/7) - 0.30) < 0.01 and abs(thr(0) - 0.065) < 0.003
oklo = 4e-9/1.8e9
assert 2.1e-18 < oklo < 2.3e-18
# room for a clock detection, portal, 1 + w0 = 0.1: between the Oklo average rate and the ceiling
assert 25 < ceil(2/7, 0.1)/oklo < 30 and N5/ceil(2/7, 0.1) > 1.6
# published ceiling for the Higgs case (Dent, Stern, Wetterich 2008): 3.3e-16 per year on ln(v/M_X), times 7/9
assert abs(3.3e-16*7/9 - 2.6e-16) < 1e-17
print("PASS R452")

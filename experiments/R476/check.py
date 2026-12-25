"""R476: the numbers of R468, R473 and R474 agree."""
import math
ours, fit_hard, fit_joint, au_exact = 5.6e-5, 5.4e-5, 3.1e-5, 6.5e-5
assert max(ours, fit_hard, fit_joint, au_exact) / min(ours, fit_hard, au_exact) < 1.25 and fit_joint < ours
n4 = 0.02
assert 300 < n4 / ours < 400
eph = (1.5e-3, 1.8e-3)
assert 11 <= round(n4 / eph[1]) and round(n4 / eph[0]) <= 13 and 25 < eph[0] / ours < 30
assert abs(8.5e-5 / math.sqrt(2) - 6.0e-5) < 2e-6          # d_h - d_g to per reduced Planck mass
print("PASS R476")

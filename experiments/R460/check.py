"""R460: independent recomputation of the numbers changed by the proposed STO branch (7769ac9). Pure Python."""
import math

def close(x, y, tol=0.03):
    assert abs(x / y - 1) < tol, (x, y)

# inputs (STO docs/bridges.md:42-46, proofs/core_numbers.py, proofs/quadratic_field.py)
fp, kcs = 0.048, 0.002
drift = (3.1e-17 + 2 * 3.4e-17) / (1 - fp + kcs)
close(drift, 1.04e-16, 0.005)
old = 8.4e-17

# theory.md
close(4e-7 / (1 - fp), 4.2e-7, 0.005)                     # methanol
oklo, age = 4e-9, 1.8e9
close(oklo / age, 2.2e-18, 0.015)                         # average rate
assert round(drift / (oklo / age)) == 47
close(0.1019 / 10e6, 1e-8)                                # second solution
single = [x / 10e6 for x in (0.020, 0.073, 0.026)]
assert round(min(single) * 1e9) == 2 and round(max(single) * 1e9) == 7
for s in (0.093, 0.109):                                  # strange quark, clocks and quasars
    assert 0.045 < (1 - fp) / (1 - s) - 1 < 0.075
    assert 0.045 < (1 - fp + kcs) / (1 - s + kcs) - 1 < 0.075

# plan.md: trend bounds
assert round(2.4e-16 / old, 1) == 2.9 and round(1.1e-16 / old, 1) == 1.3
assert round(2.4e-16 / drift, 1) == 2.3 and round(1.1e-16 / drift, 1) == 1.1
# plan.md: N6
kq, ka, eps = 1.19e4, 0.82e4, 5e-12 / 4.707072615078
years = lambda d: 2 * math.sqrt(2) * eps / (kq * d)
assert round(years(old)) == 3 and round(years(drift), 1) == 2.4
floor = (1.0e-18 + 2 * 1.1e-18) * ka / kq
assert round(old / floor) == 38 and round(drift / floor) == 47
# plan.md: N4 (3e-8)
dq = 2.5e-12
d = math.sqrt(2) * 0.02
close(8.7e-11 / (0.093 * d), 3.3e-8)

# plan.md M180 window, dv = 1 %
h0, om, orad, zrec = 67.4 / 977.8e9, 0.315, 9.1e-5, 1100.0      # as proofs/core_numbers.py:282-283
hz = h0 * math.sqrt(om * (1 + zrec) ** 3 + orad * (1 + zrec) ** 4 + 1 - om - orad)
def low(xi):
    """Ratio drift per year at the mass whose onset is at recombination."""
    return kq * xi * hz * 1e-2 / (1 + zrec) ** 3
ooi = 3.3e-16 * kq                                        # figure-fit trend bound on the ratio (SIRA B109)
top, top_old = kq * drift, kq * old
close(top_old, 1e-12); close(top, 1.2e-12, 0.04)
close(low(1.0), 1.4e-13, 0.05); close(low(1.5), 2.2e-13, 0.05)
assert round(ooi / top_old, 1) in (3.9, 4.0) and round(ooi / top, 1) == 3.2
assert round(ooi / low(1.0)) in (27, 28) and round(ooi / low(1.5)) == 18
# not recomputed by the branch: 10-month ratios and months with the new top
print("10-month ratios at new top: %.1f to %.1f" % (1.4 * old / drift, 2.3 * old / drift))
print("months at new top: %.0f to %.0f" % (12 * (old / drift) ** (2 / 3), 17 * (old / drift) ** (2 / 3)))
print("drift %.4e, years %.2f, ooi/top %.2f, ooi/low %.1f %.1f, low %.2e %.2e" % (
    drift, years(drift), ooi / top, ooi / low(1.0), ooi / low(1.5), low(1.0), low(1.5)))
print("PASS R460")

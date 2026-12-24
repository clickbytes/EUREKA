"""R249 F05 exact checks: colour singlets carry integer charge; bounds arithmetic."""
import sympy as sp

R = sp.Rational
Qu, Qd = R(2, 3), R(-1, 3)
for nu in range(0, 5):
    for nd in range(0, 5):
        for au in range(0, 5):
            for ad in range(0, 5):
                triality = (nu + nd - au - ad) % 3
                charge = nu * Qu + nd * Qd - au * Qu - ad * Qd
                assert (charge.q == 1) == (triality == 0)
assert Qu.q == 3                      # negative control: a single quark is fractional
# Unit mismatch: commensurability puts no bound on the integers.
big = 10**30
ratio = 1 + R(1, big)
assert ratio.is_rational and ratio.q == big
print("F05 ok")

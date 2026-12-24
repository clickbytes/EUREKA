"""R223/F05: rescaling, unit counting and published-figure arithmetic."""
import sympy as sp

R = sp.Rational
alpha = sp.symbols("alpha", positive=True)
k1, k2 = sp.Matrix([5, 3]), sp.Matrix([5, -3])
p = [alpha * k1, alpha * k2, alpha * (k1 + k2)]
assert (p[0] + p[1] - p[2]).expand() == sp.zeros(2, 1)
# unit counting (1,2,1) with steps (1,1/2,1)
steps, dn = (1, R(1, 2), 1), (1, 2, 1)
assert len({s * n for s, n in zip(steps, dn)}) == 1
assert len({s * 1 for s in steps}) != 1  # negative control: one unit each fails

# first-order sensitivity, only if alpha^2 is proportional to lambda_X
rb, urb = R("137.035999206"), R("0.000000011")
cs, ucs = R("137.035999046"), R("0.000000027")
ge, uge = R("137.035999166"), R("0.000000015")


def compare(x, ux, y, uy):
    return 2 * (x - y) / y, float((x - y)) / float(sp.sqrt(ux**2 + uy**2))


d, n = compare(rb, urb, cs, ucs)
assert R("2.3e-9") < d < R("2.4e-9") and 5.4 < n < 5.6
d, n = compare(rb, urb, ge, uge)
assert R("0.5e-9") < d < R("0.7e-9") and 2.0 < n < 2.3
print("PASS R223 F05")

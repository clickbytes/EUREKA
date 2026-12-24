"""R235 F02: frame functions."""
import sympy as sp

R = sp.Rational
w = sp.exp(2 * sp.pi * sp.I / 3)
fourier = [sp.Matrix([1, w**k, w**(2 * k)]) / sp.sqrt(3) for k in range(3)]
std = [sp.Matrix([int(i == k) for i in range(3)]) for k in range(3)]
for i in range(3):
    for j in range(3):
        ip = (fourier[i].H * fourier[j])[0]
        assert abs(complex(sp.N(ip, 30)) - (i == j)) < 1e-20
psi = std[0]
ov = lambda v: sp.simplify(sp.Abs((v.H * psi)[0])**2)
assert [ov(v) for v in fourier] == [R(1, 3)] * 3
assert sum(ov(v)**2 for v in std) == 1 and sum(ov(v)**2 for v in fourier) == R(1, 3)
F = lambda c: 3 * c**2 - 2 * c**3
assert sum(F(ov(v)) for v in std) == 1 and sum(F(ov(v)) for v in fourier) == R(7, 9)
assert sum(ov(v) for v in fourier) == 1  # quadratic rule passes

# Qubit cubic rule.
x, th = sp.symbols("x theta", real=True)
c = (1 + x) / 2
assert sp.expand(F(c) - (R(1, 2) + R(3, 4) * x - x**3 / 4)) == 0
assert sp.expand(F(c) + F(1 - c) - 1) == 0
assert F(c).subs(x, 1) == 1 and sp.diff(F(c), x, 3) != 0  # not affine in n

# Trine: forced extension is not additive.
dirs = [2 * sp.pi * k / 3 for k in range(3)]
total = sum(R(2, 3) * F((1 + sp.cos(th - d)) / 2) for d in dirs)
diff = total - (1 - sp.cos(3 * th) / 8)
assert sp.simplify(sp.expand(sp.expand_trig(diff)).rewrite(sp.exp).expand()) == 0
assert sp.simplify(total.subs(th, 0)) == R(7, 8)
# Born passes the trine (control).
assert sp.simplify(sp.expand_trig(sum(R(2, 3) * (1 + sp.cos(th - d)) / 2 for d in dirs))) == 1
# The trine vectors resolve the identity.
M = sp.zeros(2)
for d in dirs:
    v = sp.Matrix([sp.cos(d / 2), sp.sin(d / 2)])
    M += R(2, 3) * v * v.T
assert sp.simplify(M - sp.eye(2)) == sp.zeros(2)

# Certainty forces the state: trace one, unit expectation on psi.
p, q, r, u = sp.symbols("p q r u")
rho = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])
assert rho.trace() == 1 and (psi.T * rho * psi)[0] == 1
mixed = sp.eye(3) / 3
assert mixed.trace() == 1 and (psi.T * mixed * psi)[0] == R(1, 3)  # without CRT

# Context dependence of normalized p=4: same first projector, two completions.
def p4(amps2):
    return [a**2 / sum(b**2 for b in amps2) for a in amps2]
assert p4([R(1, 2), R(1, 2), 0])[0] != p4([R(1, 2), R(1, 4), R(1, 4)])[0]
# Smallness alone does not keep certainty.
c_, eps = sp.symbols("c eps")
h = eps * (1 - 2 * c_)
assert sp.expand(h + h.subs(c_, 1 - c_)) == 0 and (c_ + h).subs(c_, 1) == 1 - eps
print("PASS F02")

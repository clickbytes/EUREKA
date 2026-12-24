"""R242/F04: squeezed bath, negative temperatures, coupling energy, finite baths."""
from sympy import Rational as R, symbols, cosh, sinh, simplify, exp, log, expand_log

n, r, beta, w = symbols("n r beta omega", positive=True)
extra = w * (n * cosh(2 * r) + sinh(r) ** 2 - n)
assert simplify((extra - w * (2 * n + 1) * sinh(r) ** 2).rewrite(exp)) == 0
# D(U g U+ || g) = beta*(energy added): levels 0,1,2, beta=ln2, U swaps 0 and 2
g = [R(4, 7), R(2, 7), R(1, 7)]
rho = [g[2], g[1], g[0]]
Dist = sum(p * log(p / q) for p, q in zip(rho, g))
dE = sum(i * (p - q) for i, (p, q) in enumerate(zip(rho, g)))
assert simplify(expand_log(Dist - log(2) * dE, force=True)) == 0 and dE == R(6, 7)
assert extra.subs({r: 0}) == 0                       # control: no squeezing, no excess

def allowed(bh, bc, Qh, Qc):
    return bh * Qh + bc * Qc <= 0

# beta_h<0<beta_c: W=(1+|bh|/bc)Qh is allowed, with heat from both baths
assert allowed(-1, 2, 2, 1) and not allowed(-1, 2, 2, 2)
assert (2 + 1) / R(2) == 1 + R(1, 2)
assert allowed(-1, 2, 1, 0)                          # one negative bath gives work
assert not allowed(1, 2, 1, 0)                       # control: positive bath cannot
# both negative: beta_h=-2 (hotter), beta_c=-1
assert allowed(-2, -1, 1, 5)                         # work from both baths
assert allowed(-2, -1, 1, -2) and not allowed(-2, -1, 1, -3)
# source is the colder bath: delivered heat at most (bc/bh) Qc
assert allowed(-2, -1, -R(1, 2), 1) and not allowed(-2, -1, -R(3, 4), 1)
assert 1 - R(1, 2) == R(1, 2)                        # lower bound on efficiency
# heat flows from smaller to larger beta in all sign cases
for bh, bc in [(1, 2), (-1, 2), (-2, -1)]:
    assert allowed(bh, bc, 1, -1) and not allowed(bh, bc, -1, 1)
# coupling J n_h n_c left on: swap 00<->11 (J=-3), and switching it on at the end
a, b, J = R(1, 5), R(1, 3), -3
p00, p11 = (1 - a) * (1 - b), a * b
pmix_h, pmix_c = b * (1 - a), a * (1 - b)
Qh = b - (p00 + pmix_h)
Qc = a - (p00 + pmix_c)
W = Qh + Qc - J * (p00 - p11)
assert (Qh, Qc, W) == (-R(7, 15), -R(7, 15), R(7, 15))
assert W > (1 - R(1, 2)) * Qh                        # beta_h/beta_c = ln2/ln4
q = R(1, 3) - R(1, 5)
assert (q / 2 - J * R(1, 15)) / q > 1              # ratio itself beyond Carnot and 1
print("PASS F04")

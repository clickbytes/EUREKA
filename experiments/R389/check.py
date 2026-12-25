"""R389. Check dimensionless actions on |v|<1 with v measured in units of c."""
from sympy import Rational, diff, exp, log, simplify, symbols

b, v, chi, eta = symbols("b v chi eta", real=True)
plus = (1+b)/2
minus = (1-b)/2
assert plus+minus == 1
assert simplify(plus*(1-b)*chi - minus*(1+b)*chi) == 0
log_f = plus*log(1-v) + minus*log(1+v)
f = exp(log_f)
momentum = (v+b)/(1-v**2)
energy = 1+v*momentum
assert simplify(-diff(log_f, v)-momentum) == 0
assert simplify(diff(momentum, v) + momentum*diff(log_f, v) - (1-b**2)/(1-v**2)**2) == 0
assert simplify(energy-(1+b*v)/(1-v**2)) == 0
assert simplify((energy**2-momentum**2)*(1-v**2)-(1-b**2)) == 0
assert simplify(energy.subs(v, 0)) == 1
assert momentum.subs(v, 0) == b
assert simplify((momentum*f-b)*v + f + b*v - energy*f) == 0
for sign in (-1, 1):
    assert simplify(energy+sign*momentum - (1+sign*b)/(1-sign*v)) == 0
    assert simplify(momentum.subs(b, sign)*(1-sign*v)) == sign
assert simplify((1+b)*(1-b)*eta+(1-b)*(-1-b)*eta) == 0
assert simplify(log_f.subs(v, -v)-log_f.subs(b, -b)) == 0


def term(root):
    # eta = log(root**2) and b=1/2.
    return 2*(root-1/root)/(root**2-1/root**2)


assert term(Rational(3))-term(Rational(2)) == -Rational(1, 5)
print("PASS R389 dilation weights, energy, inertia, shell, rest shift and mirrored trips")

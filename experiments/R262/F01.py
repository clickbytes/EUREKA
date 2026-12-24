"""R262 F01: the two-point balance on exact periodic fields, and the steady shear identity."""
import sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import add, mul, dx, shift, mean, dr, field, z  # noqa: E402

I = sp.I


def check(d, modes):
    u = field(modes, d)
    up = [shift(c, d) for c in u]
    adv = [add(*[mul(u[j], dx(u[i], j)) for j in range(d)]) for i in range(d)]
    advp = [shift(c, d) for c in adv]
    # advective part of d<u.u'>/dt
    lhs = -sum(mean(mul(up[i], adv[i]), d) + mean(mul(u[i], advp[i]), d) for i in range(d))
    du = [add(up[i], {k: -v for k, v in u[i].items()}) for i in range(d)]
    sq = add(*[mul(du[i], du[i]) for i in range(d)])
    D = [mean(mul(du[j], sq), d) for j in range(d)]
    div = sum(dr(D[j], j, d) for j in range(d))
    return sp.expand(lhs), sp.expand(div)


# three coupled modes, each amplitude orthogonal to its wavevector
modes2 = [((1, 0), (0, 1)), ((0, 1), (2 + I, 0)), ((1, 1), (1, -1))]
lhs, div = check(2, modes2)
assert div != 0 and sp.expand(lhs - div/2) == 0
assert sp.expand(lhs - div/4) != 0                      # negative control: wrong factor
modes3 = [((1, 0, 0), (0, 1, I)), ((0, 1, 0), (1, 0, 2)), ((1, 1, 0), (I, -I, 1))]
lhs, div = check(3, modes3)
assert div != 0 and sp.expand(lhs - div/2) == 0
bad = [((1, 0), (1, 1)), ((0, 1), (2 + I, 1)), ((1, 1), (1, 1))]
lhs, div = check(2, bad)
assert sp.expand(lhs - div/2) != 0                      # negative control: compressible

# white-forced shear: D = 0 and  -4P + 2 nu Lap S2 = 0
r, k, nu, Ip, th = sp.symbols("r k nu I theta", positive=True)
var = Ip/(nu*k**2)
S2 = 2*var*(1 - sp.cos(k*r))
P = Ip*sp.cos(k*r)
assert sp.simplify(-4*P + 2*nu*sp.diff(S2, r, 2)) == 0
assert sp.integrate((sp.sin(th + k*r) - sp.sin(th))**3, (th, 0, 2*sp.pi)).simplify() == 0

# ball integral of the constant source gives -(4/d) I R
R, s = sp.symbols("R s", positive=True)
for d in (2, 3, 4):
    assert sp.simplify(-4*sp.integrate(Ip*s**(d - 1), (s, 0, R))/R**(d - 1) + sp.Rational(4, d)*Ip*R) == 0
print("ok F01")

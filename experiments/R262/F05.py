"""R262 F05: force correction, other linear dissipations, Kolmogorov-equation form."""
import sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import add, mul, shift, mean, field  # noqa: E402

r, s, I, eta, Lf = sp.symbols("r s I eta L_f", positive=True)
P = I - eta*s**2/6
DL = -4*sp.integrate(P*s**2, s)/s**2
S = sp.expand(3*sp.integrate(s**3*DL, (s, 0, r))/r**4)
assert sp.simplify(S + sp.Rational(4, 5)*I*r*(1 - eta*r**2/(14*I))) == 0
# Moisy form: factor 5 r^2/(14 L_f^2) corresponds to eta/I = 5/L_f^2
assert sp.simplify(S.subs(eta, 5*I/Lf**2) + sp.Rational(4, 5)*I*r*(1 - sp.Rational(5, 14)*r**2/Lf**2)) == 0

# plane: odd operator cancels in <u.Lu'> + <Lu.u'>, biharmonic does not
u = field([((1, 0), (0, 1 + sp.I)), ((1, 2), (2, -1))], 2)
lap = [{k: -(k[0]**2 + k[1]**2)*v for k, v in c.items()} for c in u]


def pair(Lu):
    a = sum(mean(mul(u[i], shift(Lu[i], 2)), 2) for i in range(2))
    b = sum(mean(mul(Lu[i], shift(u[i], 2)), 2) for i in range(2))
    return sp.expand(a + b)


odd = [lap[1], {k: -v for k, v in lap[0].items()}]
assert pair(odd) == 0
bih = [{k: -(k[0]**2 + k[1]**2)**2*v for k, v in c.items()} for c in u]
assert pair(bih) != 0
print("ok F05")

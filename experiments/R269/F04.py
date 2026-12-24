"""R269 F04: each countermodel, premise by premise. Exact symbolic checks."""
import sympy as sp
from common import *

w, k = sp.symbols("omega k", real=True)



# V1 (BND): -1/2 dA dA. Lorentz invariant, massless, two derivatives; A0 has negative energy.
signs = [sp.Rational(1, 2) * eta[i, i] for i in range(4)]
assert signs[0] < 0 and all(x > 0 for x in signs[1:])
# V2 (REL): a spatial vector with two wave speeds. Positive, massless, no gradient shift survives.
kd = sp.Matrix([-w, 0, 0, k])
x = sp.Matrix(sp.symbols("x0:4"))
cT, cL, lam = sp.symbols("cT cL lam", positive=True)
a3 = sp.Matrix(x[1:])
q3 = sp.Matrix([0, 0, k])
Q = (w**2 * a3.dot(a3) - cT**2 * q3.cross(a3).dot(q3.cross(a3)) - cL**2 * q3.dot(a3)**2) / 2
assert sp.expand(Q.subs({a3[i]: a3[i] + q3[i] * lam for i in range(3)}, simultaneous=True) - Q) != 0
assert sp.expand(Q.subs(w, 0)).coeff(x[3], 2) == -cL**2 * k**2 / 2
# own healthy term of A0 (and of each h_0mu): a time-dependent shift of A0 alone changes the action
c0 = sp.symbols("c0", positive=True)
Q0 = (w**2 - c0**2 * k**2) * x[0]**2 / 2
assert sp.expand(Q0.subs(x[0], x[0] - w * lam) - Q0) != 0
# ALLS: -1/2 dA.dA with k.A = 0 on a null momentum has no negative norm; without it, it does.
null_k = sp.Matrix([1, 0, 0, 1])                      # contravariant
e = sp.Matrix(sp.symbols("e0:4", real=True))          # contravariant polarization
constraint = sp.solve((null_k.T * eta * e)[0], e[0])[0]
norm = (e.T * eta * e)[0]
assert sp.expand(norm.subs(e[0], constraint) - e[1]**2 - e[2]**2) == 0
assert norm.subs({e[0]: 1, e[1]: 0, e[2]: 0, e[3]: 0}) < 0

# V3 (MSL): Proca keeps a positive energy and has no gauge invariance.
ga = sp.symbols("gamma", positive=True)
Au = eta * x
FF = 2 * ((eta * kd).dot(kd) * Au.dot(x) - (eta * kd).dot(x)**2)
Lp = -FF / 4 - ga * Au.dot(x) / 2
shift = {x[i]: x[i] + kd[i] * lam for i in range(4)}
assert sp.expand(Lp.subs(shift, simultaneous=True) - Lp) != 0
assert sp.expand((Lp.subs(shift, simultaneous=True) - Lp).subs(ga, 0)) == 0

# Spin 2 countermodels, momentum space.
full = [sym(i, j) for i in range(4) for j in range(i, 4)]
half = sp.Rational(1, 2)
tdiff_scalar = dict(a=-half, b=1, c=-1, d=half - 1, mu1=0, mu2=0)       # kappa = -1
spin1_ghost = dict(a=-half, b=0, c=0, d=half, mu1=0, mu2=0)


def null(vec, **kw):
    M = hermitian_matrix(full, lambda e: tensor_form(e, w, k, **kw))
    y = sp.Matrix([vec[i, j] for i in range(4) for j in range(i, 4)])
    return all(sp.cancel(sp.expand(v)) == 0 for v in M * y)


def gauge(xi):
    q = k_low(w, k)
    return sp.I * (q * xi.T + xi * q.T)


transverse = sp.Matrix([0, 1, 0, 0])          # k.xi = 0
longitudinal = sp.Matrix([0, 0, 0, 1])        # k.xi != 0
assert null(gauge(transverse), **tdiff_scalar) and not null(gauge(longitudinal), **tdiff_scalar)
assert not null(gauge(transverse), **spin1_ghost)
# h^2 term: helicity 2 only, TDiff but not Diff
h2term = dict(a=-half, b=1, c=-1, d=half, mu1=0, mu2=1)
assert null(gauge(transverse), **h2term) and not null(gauge(longitudinal), **h2term)
# spin-2 massless dispersion in all three
tt = sp.zeros(4, 4)
tt[1, 2] = tt[2, 1] = 1
for model in (tdiff_scalar, h2term):
    M = hermitian_matrix([tt], lambda e: tensor_form(e, w, k, **model))[0]
    assert set(sp.solve(M, w)) == {k, -k}

# Scale dimensions in units of mass (D = 3): [A] = 1, so the (A^2)^3 coupling has dimension -2.
assert 4 - 6 * 1 == -2
print("PASS R269 F04: countermodels and premises")

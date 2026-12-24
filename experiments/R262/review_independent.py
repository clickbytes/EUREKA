"""R262 independent review checks. Exact arithmetic. No import of the author's code."""
from itertools import product
from math import prod
import sympy as sp

R = sp.Rational
I_ = sp.I


# ---------- periodic fields as {wavevector: amplitude tuple}; exact x-averages ----------
def real_field(modes):
    u = {}
    for k, a in modes:
        assert sum(x*y for x, y in zip(k, a)) == 0          # incompressible
        u[k] = tuple(sp.sympify(x) for x in a)
        u[tuple(-x for x in k)] = tuple(sp.conjugate(x) for x in a)
    return u


def sphere_moment(alpha, d):
    """<n1^a1 ... nd^ad> on the unit sphere S^{d-1}."""
    if any(a % 2 for a in alpha):
        return 0
    num = prod(int(sp.factorial2(a - 1)) if a else 1 for a in alpha)
    den = prod(d + 2*j for j in range(sum(alpha)//2))
    return R(num, den)


def structure(u, d, order=5):
    """S(t n) and D_L(t n) as series in t with polynomial coefficients in n."""
    n = sp.symbols(f"n1:{d + 1}")
    t = sp.Symbol("t")

    def inc(k):                                             # exp(i t k.n) - 1
        kn = sum(a*b for a, b in zip(k, n))
        return sum((I_*kn*t)**m/sp.factorial(m) for m in range(1, order - 1))

    E = {k: inc(k) for k in u}
    S, D = 0, 0
    for k, l in product(u, u):
        m = tuple(-a - b for a, b in zip(k, l))
        if m not in u:
            continue
        pk = sum(a*b for a, b in zip(u[k], n))
        pl = sum(a*b for a, b in zip(u[l], n))
        pm = sum(a*b for a, b in zip(u[m], n))
        e = sp.expand(E[k]*E[l])
        e = sum(e.coeff(t, i)*t**i for i in range(order))
        e = sp.expand(e*E[m])
        e = sum(e.coeff(t, i)*t**i for i in range(order + 1))
        S += pk*pl*pm*e
        D += pm*sum(a*b for a, b in zip(u[k], u[l]))*e
    return sp.expand(S), sp.expand(D), n, t


def sphere_average(expr, n, t, order):
    d = len(n)
    out = []
    for i in range(order + 1):
        c = expr.coeff(t, i)
        if c == 0:
            out.append(sp.S.Zero)
            continue
        out.append(sp.expand(sum(co*sphere_moment(al, d) for al, co in sp.Poly(c, *n).terms())))
    return out


for d, modes in (
    (2, [((1, 0), (0, 1)), ((1, 2), (2 + I_, -1 - I_/2)), ((2, 2), (1 - 2*I_, -1 + 2*I_))]),
    (3, [((1, 0, 0), (0, 1, I_)), ((0, 1, 0), (2, 0, 1 + 2*I_)), ((1, 1, 0), (1 + I_, -1 - I_, 3))]),
):
    S, D, n, t = structure(real_field(modes), d)
    Sa, Da = sphere_average(S, n, t, 5), sphere_average(D, n, t, 5)
    assert any(x != 0 for x in Sa), (d, Sa)                 # the test is not empty
    # sphere averages obey the "isotropic" relation with NO isotropy
    for i in range(6):
        assert sp.simplify(Da[i] - sp.Integer(i + d + 1)*Sa[i]/3) == 0, (d, i, Sa[i], Da[i])
    # negative control: the same relation fails direction by direction
    pt = {n[0]: 1, **{x: 0 for x in n[1:]}}
    pt2 = {n[0]: R(3, 5), n[1]: R(4, 5), **{x: 0 for x in n[2:]}}
    bad = any(sp.simplify((D.coeff(t, i) - (i + d + 1)*S.coeff(t, i)/3).subs(p)) != 0
              for i in range(6) for p in (pt, pt2))
    assert bad

# ---------- angle-averaged longitudinal law from the angle-averaged vector law ----------
r, s, I, eta, nu, k, c, tt = sp.symbols("r s I eta nu k c t", positive=True)
S_of = lambda d, DL: sp.simplify(3*sp.integrate(s**d*DL, (s, 0, r))/r**(d + 1))
for d in (2, 3, 4, 5):
    assert S_of(d, -R(4, d)*I*s) == -R(12, d*(d + 2))*I*r
assert S_of(3, -R(4, 3)*I*s) == -R(4, 5)*I*r

# ---------- own tensor derivation: B = a nnn + b delta n + c(delta n + delta n) ----------
for d in (2, 3, 4):
    b = sp.Function("b")(r)
    cc = -(r*b.diff(r) + (d - 1)*b)/2                      # from the delta_ij part of div = 0
    a = -d*b - 2*cc                                        # from the regular trace
    assert sp.simplify(a.diff(r) + (d - 1)*a/r + 2*cc.diff(r) - 2*cc/r) == 0
    S3 = 6*(a + b + 2*cc)
    J = 2*((a + d*b + 2*cc) + 2*(a + b + (d + 1)*cc))
    assert sp.simplify(S3 + 6*(d - 1)*b) == 0
    assert sp.simplify(J - (r*S3.diff(r) + (d + 1)*S3)/3) == 0

# ---------- plane ----------
assert S_of(2, 2*I*s) == R(3, 2)*I*r
assert S_of(2, sp.integrate(eta*s**3, s)/s) == eta*r**3/8
# force correction, d = 3
DL = -4*sp.integrate((I - eta*s**2/6)*s**2, s)/s**2
assert sp.simplify(S_of(3, DL) + R(4, 5)*I*r*(1 - eta*r**2/(14*I))) == 0

# ---------- Burgers ----------
U = {1: 1 + I_, 2: 2 - I_, 3: R(1, 2)}
U.update({-m: sp.conjugate(v) for m, v in list(U.items())})
z = sp.Symbol("z")
adv = 0
S1 = 0
for p, q in product(U, U):
    m = -p - q
    if m not in U:
        continue
    w = U[p]*U[q]*U[m]
    # -<U' U dU> - <U dU' U'> for d<U U'>/dt
    adv += -w*I_*m*z**p - w*I_*m*z**(p + m)
    S1 += w*(z**p - 1)*(z**q - 1)*(z**m - 1)
dr = lambda e: sp.expand(I_*z*sp.diff(e, z))
assert sp.expand(S1) != 0
assert sp.simplify(sp.expand(adv - dr(sp.expand(S1))/6)) == 0
ph = sp.Symbol("phi")
for d, m4 in ((2, R(3, 8)), (3, R(1, 5))):
    assert sphere_moment((4,) + (0,)*(d - 1), d) == m4 == R(3, d*(d + 2))
    assert -12*m4 == 3*(-R(12, d*(d + 2)))
assert -12*sphere_moment((4, 0, 0), 3) == -R(12, 5)

# ---------- model A: directional and averaged ----------
th = sp.Symbol("theta")
assert sp.integrate(-6*sp.sin(th)**3*sp.cos(th)**2, (th, 0, sp.pi))/2 == -R(4, 5)
assert -6*(sphere_moment((2, 0, 2), 3) + sphere_moment((0, 2, 2), 3)) == -R(4, 5)

# ---------- advective coefficient c: u = v/c solves u_t + c u.grad u = ... ----------
Iv = sp.Symbol("Iv", positive=True)
Iu = Iv/c**2
Su = (-R(4, 5)*Iv*r)/c**3
assert sp.simplify(Su + R(4, 5)*Iu*r/c) == 0
assert sp.simplify((Su - (-R(4, 5)*Iu*r)).subs(c, 2)) != 0     # 4/5 fails for c = 2

# ---------- one-mode models ----------
var = I/(nu*k**2)
assert sp.limit(nu*var, nu, 0) == I/k**2
assert sp.limit((nu*var).subs(k, nu**R(-1, 4)), nu, 0) == 0
# transient from rest, fixed k, white force: steady state is the only premise lost
v = I/(nu*k**2)*(1 - sp.exp(-2*nu*k**2*tt))
assert v.subs(tt, 0) == 0
assert sp.simplify(v.diff(tt) + 2*nu*k**2*v - 2*I) == 0
assert sp.limit(nu*v, nu, 0) == 0                             # WAD holds
assert sp.limit(nu*k**2*v, nu, 0) == 0                        # loss -> 0, input stays I
assert sp.limit(v, nu, 0) == 2*I*tt                           # increments uniformly small
g1, g2 = sp.symbols("g1 g2")
du = g1*(sp.cos(k*r) - 1) + g2*sp.sin(k*r)
odd = sp.Poly(sp.expand(du**3), g1, g2)
assert all(sum(m) % 2 == 1 for m in odd.monoms())             # centred Gaussian: S = 0
assert -R(4, 5)*I*r != 0                                      # law written with input I fails

# ---------- second round: the steps of the author's sphere proof, on anisotropic fields ----------
def tensor_steps(u, d, order=5):
    n = sp.symbols(f"n1:{d + 1}")
    t = sp.Symbol("t")
    a = g = tn = 0
    for k, l in product(u, u):
        m = tuple(-x - y for x, y in zip(k, l))
        if m not in u:
            continue
        mn = sum(x*y for x, y in zip(m, n))
        e = sum((I_*mn*t)**j/sp.factorial(j) for j in range(order + 1))
        dot = lambda v: sum(x*y for x, y in zip(v, n))
        a += dot(u[k])*dot(u[l])*dot(u[m])*e
        g += sum(x*y for x, y in zip(u[k], u[m]))*dot(u[l])*e
        tn += sum(x*y for x, y in zip(u[k], u[l]))*dot(u[m])*e
    return [sp.expand(x) for x in (a, g, tn)] + [n, t]


for d, modes in (
    (2, [((1, 0), (0, 1)), ((1, 2), (2 + I_, -1 - I_/2)), ((2, 2), (1 - 2*I_, -1 + 2*I_))]),
    (3, [((1, 0, 0), (0, 1, I_)), ((0, 1, 0), (2, 0, 1 + 2*I_)), ((1, 1, 0), (1 + I_, -1 - I_, 3))]),
):
    u = real_field(modes)
    a, g, tn, n, t = tensor_steps(u, d)
    S, D, _, _ = structure(u, d)
    aa, ga, ta, Sa, Da = (sphere_average(x, n, t, 5) for x in (a, g, tn, S, D))
    assert any(x != 0 for x in aa)
    for i in range(6):
        assert sp.simplify(ta[i]) == 0                                       # step 1
        assert sp.simplify(ga[i] - sp.Integer(i + d + 1)*aa[i]/2) == 0       # step 2
        assert sp.simplify(Sa[i] - 6*aa[i]) == 0                             # step 3
        assert sp.simplify(Da[i] - 4*ga[i]) == 0

print("PASS R262 review")

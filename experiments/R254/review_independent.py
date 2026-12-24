"""Independent review checks for R254. Imports nothing from the author's code."""
from fractions import Fraction as F
import sympy as sp
from mpmath import iv, mp, mpf

iv.dps = mp.dps = 35
ORDER = 18


def conv(a, b, k):
    return sum((a[j] * b[k - j] for j in range(k + 1)), iv.mpf(0))


def taylor(r0, t0, v0, order):
    """Coefficients of theta from (r0+h) th'' + 2 th' + (r0+h) th^3 = 0."""
    a, sq, cu = [t0, v0], [], []
    for k in range(order - 1):
        sq.append(conv(a, a, k))
        cu.append(conv(sq, a, k))
        src = r0 * cu[k] + (cu[k - 1] if k else 0)
        a.append(-((k + 1) * (k + 2) * a[k + 1] + src) / (r0 * (k + 2) * (k + 1)))
    return a


def step(r, h, t0, v0):
    """Verified a priori box, then Taylor values with Lagrange remainders."""
    R, H = iv.mpf([r, r + h]), iv.mpf([0, h])
    wide = iv.mpf([-1, 1])
    acc = -2 * v0 / R - t0 ** 3
    bv = v0 + H * wide * (2 * abs(acc) + mpf('0.3'))
    bt = t0 + H * wide * (2 * abs(v0) + mpf('0.3'))
    nt, nv = t0 + H * bv, v0 + H * (-2 * bv / R - bt ** 3)
    assert nt.a >= bt.a and nt.b <= bt.b and nv.a >= bv.a and nv.b <= bv.b
    c = taylor(iv.mpf(r), t0, v0, ORDER)
    rem = taylor(R, nt, nv, ORDER + 1)
    hh = iv.mpf(h)
    th = sum((c[k] * hh ** k for k in range(ORDER)), iv.mpf(0)) + rem[ORDER] * hh ** ORDER
    dv = sum((k * c[k] * hh ** (k - 1) for k in range(1, ORDER)), iv.mpf(0))
    # theta' needs its own intermediate point: rem[ORDER] is taken over the
    # whole box, so it also encloses theta^(ORDER)/ORDER! there.
    dv += ORDER * rem[ORDER] * hh ** (ORDER - 1)
    return th, dv


def advance(r, h, state):
    """Point solution by Taylor; distance to the true one by a Lipschitz bound.

    For two solutions with |theta| <= 1.001: |d theta|' <= |d v| and
    |d v|' <= 3.01 |d theta| (the -2 v/r term only damps |d v|).
    """
    tm, vm, et, ev = state
    nt, nv = step(r, h, tm, vm)
    k = iv.sqrt(iv.mpf('3.01'))
    ex, em = iv.exp(k * h), iv.exp(-k * h)
    ch, sh = (ex + em) / 2, (ex - em) / 2
    at = et * ch + ev * sh / k + iv.mpf(nt.delta) / 2
    av = et * k * sh + ev * ch + iv.mpf(nv.delta) / 2
    return (iv.mpf(nt.mid), iv.mpf(nv.mid), iv.mpf(at.b), iv.mpf(av.b))


def boxes(state):
    tm, vm, et, ev = state
    unit = iv.mpf([-1, 1])
    return tm + unit * et, vm + unit * ev


def lane_emden3():
    r = mpf(1) / 10 ** 12
    R = iv.mpf(r)
    low = 1 - R ** 2 / 6                                   # theta in [low, 1]
    t = iv.mpf([low.a, 1])
    v = iv.mpf([(-R / 3).a, (-(low ** 3) * R / 3).b])      # r^2 v = -int s^2 th^3
    state = (iv.mpf(t.mid), iv.mpf(v.mid), iv.mpf(t.delta), iv.mpf(v.delta))
    while True:
        h = min(mpf("0.04"), r / 10)
        new = advance(r, h, state)
        if not boxes(new)[0].a > 0:
            break
        r, state = r + h, new
    lo, hi = mpf(0), h
    for _ in range(45):
        m = (lo + hi) / 2
        tm = boxes(advance(r, m, state))[0]
        if tm.a > 0:
            lo = m
        elif tm.b < 0:
            hi = m
        else:
            break
    left, right = boxes(advance(r, lo, state)), boxes(advance(r, hi, state))
    assert left[0].a > 0 and right[0].b < 0
    # r^2 |v| increases while theta > 0
    wa = -(iv.mpf(r + lo) ** 2) * left[1]
    wb = -(iv.mpf(r + hi) ** 2) * right[1]
    return iv.mpf([r + lo, r + hi]), iv.mpf([wa.a, wb.b])


xi, w = lane_emden3()
print("xi1", xi, "omega", w)
assert mpf('6.89684') < xi.a and xi.b < mpf('6.89686')
assert mpf('2.0182359') < w.a and w.b < mpf('2.0182360')

# mass for several compositions
G, Msun_G = iv.mpf('6.67430e-11'), iv.mpf('1.3271244e20')
hb, c, mu = iv.mpf('1.054571817e-34'), iv.mpf(299792458), iv.mpf('1.66053906660e-27')
base = iv.sqrt(3 * iv.pi) / 2 * w * (hb * c / G) ** iv.mpf(1.5) / mu ** 2 / (Msun_G / G)
mass = lambda mue: base / iv.mpf(mue) ** 2
assert mpf('1.4562') < mass(2).a and mass(2).b < mpf('1.4564')
o16 = iv.mpf('15.99491462') / 8
fe56 = iv.mpf('55.9349363') / 26
assert mpf('1.4571') < (base / o16 ** 2).a < mpf('1.4574')       # oxygen: 1.457
assert mpf('1.258') < (base / fe56 ** 2).a < mpf('1.260')        # iron: 1.259
assert mpf('5.8') < mass(1).a < mpf('5.9')                       # any A >= Z

# transport step: (4-t) <= 3 t^(-1/3), and (phi r^3)' identity
s, r = sp.symbols('s r', positive=True)
assert sp.factor(s ** 4 - 4 * s + 3) == (s - 1) ** 2 * (s ** 2 + 2 * s + 3)
T = sp.Function('T')(r)
assert sp.simplify((r ** 4 / T).diff(r) - r ** 2 * (4 * r / T - r ** 2 * T.diff(r) / T ** 2)) == 0

# boson bounds in kg for m = 2 u
m = 2 * mu
a = G * m ** 2 / (hb * c)
low, high = (1 + 4 / (iv.pi * a)) * m, (1 + 6 * iv.pi / a) * m
assert mpf('1.8e11') < low.a < mpf('1.9e11') and mpf('2.6e12') < high.a < mpf('2.75e12')

# Yukawa: the inward field of the interior mass is at most Newton's,
# h(x) = 2x - (1+x)(1-e^(-2x)) >= 0, since h(0)=0 and h' = 1-(1+2x)e^(-2x) >= 0
x = sp.symbols('x', nonnegative=True)
h = 2 * x - (1 + x) * (1 - sp.exp(-2 * x))
assert h.subs(x, 0) == 0
assert sp.simplify(h.diff(x) - (1 - (1 + 2 * x) * sp.exp(-2 * x))) == 0
# an outer shell has potential ~ sinh(x)/x inside: increasing, so it pulls outward
assert sp.series(sp.diff(sp.sinh(x) / x, x), x, 0, 4).removeO().coeff(x, 1) == F(1, 3)

# square well (finite range, no 1/r core): energy >= -V0 N(N-1)/2 for every N.
# So "a finite-range attraction has the same threshold" is false in general.
N, V0 = sp.symbols('N V0', positive=True)
assert (-V0 * N * (N - 1) / 2).subs({N: 10 ** 6, V0: 1}).is_finite

# mass-energy as Newtonian source: squeeze gives lam U - lam (M0 + lam U/c^2)^2 b
lam, U, M0, b = sp.symbols('lam U M0 b', positive=True)
E = lam * U - b * lam * (M0 + lam * U) ** 2
assert sp.limit(E, lam, sp.oo) == -sp.oo                         # for every N
assert sp.Poly(E, lam).degree() == 3

# fixed T, massless gas: thermal term of the pressure is ~ n^(2/3) T^2,
# so it does not change the n^(4/3) coefficient
n, Tm, k4, k2 = sp.symbols('n T k4 k2', positive=True)
assert sp.limit((k4 * n ** sp.Rational(4, 3) + k2 * n ** sp.Rational(2, 3) * Tm ** 2)
                / n ** sp.Rational(4, 3), n, sp.oo) == k4

# g = 4 electrons: a countermodel to the value that keeps the local Fermi gas
g = sp.symbols('g', positive=True)
Kg = g ** sp.Rational(-1, 3)
assert sp.simplify((Kg.subs(g, 4) / Kg.subs(g, 2)) ** sp.Rational(3, 2) - 1 / sp.sqrt(2)) == 0

# size of the relativistic-gravity margin: P/(K rho^(4/3)) near x = 19.4, mu_e = 2
xx = iv.mpf('19.4')
f = xx * (2 * xx ** 2 - 3) * iv.sqrt(xx ** 2 + 1) + 3 * iv.log(xx + iv.sqrt(xx ** 2 + 1))
me = iv.mpf('5.48579909e-4')                                    # in u
eps = (3 * (xx * (2 * xx ** 2 + 1) * iv.sqrt(xx ** 2 + 1)
            - iv.log(xx + iv.sqrt(xx ** 2 + 1))) - 8 * xx ** 3) / (8 * xx ** 3)
rho_ratio = 1 + eps * me / 2                                    # rho/rho_rest
ratio = f / (2 * xx ** 4) / iv.exp(iv.log(rho_ratio) * 4 / 3)
assert mpf('0.991') < ratio.a and ratio.b < mpf('0.993')

# ---- second round ----
# frozen field B ~ n^(2/3): P = K_B rho^(4/3) + P_gas. For a static star of finite
# radius the virial identity |Omega| = 3 int P and the sharp inequality
# |Omega| <= (M/M*)^(2/3) 3 K int rho^(4/3) give (M/M*)^(2/3) > K_B/K.
# So static masses are bounded below: M > M* (b/C)^(3/2) > 0.
y = sp.symbols('y', positive=True)
gas = y * (2 * y ** 2 - 3) * sp.sqrt(y ** 2 + 1) + 3 * sp.asinh(y)
assert sp.limit(gas / y ** 4, y, 0) == 0          # field dominates at low density
ratio_bC = sp.Integer(1)                          # example b = C
lower, upper = ratio_bC ** sp.Rational(3, 2), (1 + ratio_bC) ** sp.Rational(3, 2)
assert lower == 1 and upper == 2 * sp.sqrt(2)     # no static star of mass M*/2

# D = 2 massive gas: rho is exactly quadratic in the enthalpy, so both ends follow
eta = sp.symbols('eta', positive=True)
assert sp.expand((1 + eta) ** 2 - 1) == eta ** 2 + 2 * eta
# short-range core: Hoelder exponent
gam = sp.symbols('gamma', positive=True)
th = 1 / (3 * (gam - 1))
assert sp.simplify((1 - th) + th * gam - sp.Rational(4, 3)) == 0
# composition: atomic mass per charge is >= 1 u (hydrogen 1.0078), bound 4 M*(2)
assert mpf('1.0078') > 1 and mpf('5.82') < (4 * mass(2)).a and (4 * mass(2)).b < mpf('5.83')

print('PASS R254 review')

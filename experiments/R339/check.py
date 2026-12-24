"""R339: identities behind F01-F04 (sympy) and the constants (quadrature)."""
import sympy as sp
from mpmath import mp, mpf, quad, sqrt, findroot, inf

a, a1, m, eps, x, k, mu = sp.symbols("a a1 m eps x k mu", positive=True)
L = eps / a1**2 - m / a1**3
f = m / a + L * a**2
v2 = f - eps
w = 1 / x - k + (k - 1) * x**2
zero = lambda e: sp.simplify(e) == 0

# F01: the slowest history, its derivative rule, turnaround, scaling
assert zero(sp.diff(f / a**2, a) + 3 * m / a**4)
assert zero(f.subs(a, a1) - eps)
assert zero(v2.subs({a: a1 * x, eps: k * m / a1}) - m / a1 * w)
# cut derivative of J*: -(a/v)(f + a f'/2)
v = sp.sqrt(v2)
d = -a * (eps - v2) / v - sp.diff(a**2 * v, a)
assert zero(d + a / v * (f + a * sp.diff(f, a) / 2))
assert zero(f + a * sp.diff(f, a) / 2 - (m / (2 * a) + 2 * L * a**2))
assert zero(sp.diff(w, k) - (x**2 - 1))
# general form: constants
assert sp.Rational(4, 3) * sp.Rational(1, 8) == sp.Rational(1, 6) < sp.Rational(1, 4)
assert zero(sp.sqrt(sp.Rational(1, 2)) * sp.Rational(1, 2)**sp.Rational(3, 2) - sp.Rational(1, 4))
# F03: a f* at the turnaround, monotonicity of kappa w
assert zero((a * f).subs(a, a1) - eps * a1)
assert zero(sp.diff(k * w, k) - (1 - x) * (1 + x + x**2 - 2 * k * x * (1 + x)) / x)

mp.dps = 25
q = lambda y, c: 1 + y + y * y - c * y * (1 + y)          # x w = (1-x) q
X = lambda t: 1 - t * t                                    # removes end singularities
I = lambda c: quad(lambda t: 2 * sqrt(X(t)) * (c * X(t) - t * t * q(X(t), c)) / sqrt(q(X(t), c)), [0, 1])
ks = findroot(I, mpf("0.516"))
assert abs(ks - mpf("0.5159949")) < mpf("1e-7")
assert I(ks - mpf("0.001")) < 0 < I(ks + mpf("0.001"))
assert abs(1 / ks - mpf("1.938")) < mpf("0.001")           # STO H3
T = lambda c: 2 * c**1.5 * quad(lambda t: 2 * sqrt(X(t) / q(X(t), c)), [0, 1])
F = lambda c: (2 * c**1.5 * quad(lambda t: 2 * sqrt(X(t)) * t * t / sqrt(q(X(t), c)), [0, 1])
               + 2 * sqrt(c) * quad(lambda t: 2 * t * t * sqrt(X(t) * q(X(t), c)), [0, 1]))
K = T(ks)
assert abs(K - mpf("0.912846")) < mpf("1e-6") and abs(F(ks) - K) < mpf("1e-15")
assert F(ks) < F(mpf("0.6")) < F(mpf("0.75"))
g = quad(lambda y: sqrt(y * (1 - y / mpf("1.3")) / mpf("1.3")), [0, 1])
assert abs(4 * g - mpf("1.68554")) < mpf("1e-5") and mpf("0.75") * 4 * g > K
for e, om in [("0.0031", "0.29"), ("0.001", "0.315"), ("0.0001", "0.315")]:
    e, om = mpf(e), mpf(om)
    b = ks * om / e
    age = quad(lambda s: 2 * s / sqrt(om / s**2 - e + (e / b**2 - om / b**3) * s**4), [0, 1])
    assert age < mpf("1.25")
    print(e, om, float(b), float((K * om / e**1.5 - mpf("1.25")) * mpf("14.507")))
# negative control: a larger constant is false; dust + constant at kappa = 0.515 has J < 0,
# and at kappa* it meets J = 0 with a1 = kappa* m/eps < 0.52 m/eps
assert I(mpf("0.515")) < 0 and abs(I(ks)) < mpf("1e-20") and ks < mpf("0.52")

# rigorous enclosure: x = sin^2(th) makes the integrands smooth; midpoint rule
# h f(mid) + h^3 f''([cell])/24, with f'' in interval arithmetic
from mpmath import iv
iv.dps = 20
class Jet:
    def __init__(s, f, d=0, e=0): s.f, s.d, s.e = f, d, e
    def __add__(a, b):
        b = b if isinstance(b, Jet) else Jet(b)
        return Jet(a.f + b.f, a.d + b.d, a.e + b.e)
    __radd__ = __add__
    def __mul__(a, b):
        b = b if isinstance(b, Jet) else Jet(b)
        return Jet(a.f * b.f, a.d * b.f + a.f * b.d, a.e * b.f + 2 * a.d * b.d + a.f * b.e)
    __rmul__ = __mul__
    def __neg__(a): return a * -1
    def __sub__(a, b): return a + (-b)
    def __rsub__(a, b): return -a + b
    def rsqrt(a):
        r = 1 / iv.sqrt(a.f)
        d1, d2 = -r / (2 * a.f), 3 * r / (4 * a.f**2)
        return Jet(r, d1 * a.d, d2 * a.d**2 + d1 * a.e)

def enclose(g, n=400):
    h = iv.pi / 2 / n
    tot = iv.mpf(0)
    for i in range(n):
        cell = iv.mpf([(h * i).a, (h * (i + 1)).b])
        mid = h * (2 * i + 1) / 2
        jets = []
        for t in (mid, cell):
            sn, cs = iv.sin(t), iv.cos(t)
            jets.append(g(Jet(sn, cs, -sn), Jet(cs, -sn, -cs)))
        tot += h * jets[0].f + h**3 * jets[1].e / 24
    return tot

def qj(S, c, k):   # q(x) with x = S^2, and c^2 = cos^2
    y = S * S
    return 1 + y + y * y - y * (1 + y) * k

def iI(k): k = iv.mpf(k); return enclose(lambda S, C: 2 * S * S * (S * S * k - C * C * qj(S, C, k)) * qj(S, C, k).rsqrt())
def iT(k): k = iv.mpf(k); return 4 * k * iv.sqrt(k) * enclose(lambda S, C: S * S * qj(S, C, k).rsqrt())

assert iI("0.51599").b < 0 < iI("0.51600").a               # kappa* in (0.51599, 0.51600)
# T rises with kappa (kappa^(3/2) up, q down), so K lies between the two ends
Klo, Khi = iT("0.51599").a, iT("0.51600").b
assert iv.mpf("0.9128").b < Klo and Khi < iv.mpf("0.9129").a
m13 = iv.mpf("1.3")
def gi(S, C):
    y = (1 - S * S * (1 / m13)) * (1 / m13)
    return 2 * S * S * C * (y * y.rsqrt())
assert (4 * enclose(gi) * iv.mpf("0.75")).a > Khi
# review 1: a shallow cut breaks the bound on the kept time
kc = mpf("0.70")
vv = lambda y: sqrt((1 / y - kc + (kc - 1) * y * y) / kc)   # v / sqrt(eps), y = a/a1
half = lambda c: quad(lambda y: y * (1 / vv(y) - vv(y)), [c, 1]) - c * c * vv(c)
c = findroot(half, mpf("0.57"))
kept = 2 * kc * quad(lambda y: 1 / vv(y), [c, 1])
assert abs(c - mpf("0.8106")) < mpf("1e-3") and abs(kept - mpf("0.793")) < mpf("1e-3") and kept < mpf("0.9128")
# E4: the largest dark energy at the turnaround
top = 3 * m / (2 * eps)
assert zero(sp.diff(L, a1).subs(a1, top)) and zero(L.subs(a1, top) - 4 * eps**3 / (27 * m**2))
assert 4 * 0.0031**3 / (27 * 0.29**2) < 5.3e-8
print("PASS R339")

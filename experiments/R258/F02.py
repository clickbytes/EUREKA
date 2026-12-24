"""Exact checks for F02."""
import sympy as sp
from common import x, w, zero, defects, parts, hilbert

t = sp.symbols("t", positive=True)
I = sp.I
lor = 1 / (25 - x**2 - 6 * I * x)          # poles +-4 - 3i
assert all(zero(d) for d in defects(lor))

# constant at infinity: free, and needed in the relations
assert all(zero(d) for d in defects(lor + 3, const=3))
assert zero(parts(lor + 3)[0].subs(x, w) - hilbert(parts(lor)[1]) - 3)   # negative control: constant omitted
re, im = parts(lor + 3)
assert zero(im - parts(lor)[1])
assert zero((re - parts(lor)[0]) - 3)          # same absorption, Re differs by 3
# chi = 1 (K = delta): absorption zero, unsubtracted relation gives 0 != 1
assert parts(sp.Integer(1) + 0 * x) == (1, 0)

# delay: the arc average of exp(i z) is bounded by int_0^pi exp(-R sin th) <= pi (1-exp(-R))/R -> 0
R = sp.symbols("R", positive=True)
assert sp.limit(sp.pi * (1 - sp.exp(-R)) / R, R, sp.oo) == 0

# REA: complex kernel
cplx = I / (1 - I * x)
rec = parts(cplx)[0]
assert zero(rec + rec.subs(x, -x))             # Re odd: the form over x>0 (even in w) cannot hold
assert not zero(rec)

# polynomial growth: one subtraction at i for chi = -i a w
a = sp.symbols("a", positive=True)
h = sp.cancel((-I * a * x - (-I * a * I)) / (x - I))
assert zero(h + I * a)                          # constant: n=1 is not enough
h2 = sp.cancel((-I * a * x - (-I * a * I) - (-I * a) * (x - I)) / (x - I) ** 2)
assert zero(h2)                                 # n=2: remainder zero, chi fixed up to degree 1

# Drude conductor
wp, g = sp.Integer(2), sp.Integer(3)
drude = -wp**2 / (x**2 + I * g * x)
dc = wp**2 / g
assert zero(drude - (I * dc / x - (wp**2 / g) / (g - I * x)))
d1, d2 = defects(drude, dc=dc)
assert zero(d1) and zero(d2)
assert not zero(defects(drude)[1])              # second relation fails without dc term

# lossless line: delta functions give Re chi
x0 = sp.symbols("x0", positive=True)
assert zero(sp.Rational(2, 1) / sp.pi * x0 * (sp.pi / (2 * x0)) / (x0**2 - w**2) - 1 / (x0**2 - w**2))

# passive Herglotz: chi_inf + nu/(x0^2 - om^2)
p, q, cinf, nu = sp.symbols("p q cinf nu", positive=True)
om = p + I * q
val = om * nu / (x0**2 - om**2)
num, den = sp.fraction(sp.factor(sp.together(sp.im(sp.expand_complex(val)))))
assert all(c > 0 for c in sp.Poly(sp.expand(num), p, q, nu, x0).coeffs())
assert den.subs({p: 2, q: 1, x0: 3}) > 0
assert sp.im(sp.expand_complex(om * cinf)) == q * cinf
assert sp.im(sp.expand_complex(om * (-cinf))) == -q * cinf     # negative control: chi_inf < 0 is not passive

# sum rule, Drude: int_0^oo x Im chi = pi wp^2/2
G, W = sp.symbols("G W", positive=True)
assert zero(sp.integrate(W**2 * G / (t**2 + G**2), (t, 0, sp.oo)) - sp.pi * W**2 / 2)
# Debye (no inertia): x Im chi -> 1
deb = parts(1 / (1 - I * x))[1]
assert sp.limit(x * deb, x, sp.oo) == 1
y = sp.symbols("y", positive=True)
assert zero(sp.integrate(sp.apart(t**2 / ((1 + t**2) * (4 + t**2)), t), (t, 0, sp.oo)) * 2 / sp.pi - sp.Rational(1, 3))   # y=2: 1/(1+y)
# after review: delta'' has no absorption; sum-rule witnesses
assert sp.im((-I * x) ** 2) == 0 and sp.expand((-I * x) ** 2) == -x**2
b = sp.symbols("b", real=True)
ext = sp.integrate(t * sp.exp(-(1 + I * x) * t), (t, 0, sp.oo), conds="none")    # int_0^oo s e^{-(1+ix)s}
assert zero(ext - 1 / (1 + I * x) ** 2)
extra = x * (-b) * parts(1 / (1 + I * x) ** 2)[1]        # chi_extra = -b/(1+ix)^2
assert zero(extra - 2 * b * x**2 / (1 + x**2) ** 2)
assert zero(sp.integrate(2 * t**2 / (1 + t**2) ** 2, (t, 0, sp.oo)) - sp.pi / 2)
assert parts(-1 / (1 + x**2))[1] == 0                    # inverted oscillator: integral 0
# second review: complex kernel changes the sum rule by -b
ck = sp.integrate(t**2 * sp.exp(-(1 - I * x) * t), (t, 0, sp.oo), conds="none")
assert zero(ck - 2 / (1 - I * x) ** 3)
gain = 2 * x * (1 - 3 * x**2) / (1 + x**2) ** 3               # x Im(i ck), b=1
assert zero(x * (I * 2 / (1 - I * x) ** 3 - (-I) * 2 / (1 + I * x) ** 3) / (2 * I) - gain)
assert zero(sp.integrate(sp.apart(gain.subs(x, t), t), (t, 0, sp.oo)) + 1)
print("F02 ok")

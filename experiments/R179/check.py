"""R179. Exact moment, speed, inversion and displacement controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


def h(x):
    return sp.sqrt(1-x**2)


# F01. Constant E with X=mc^2/E. Per-segment contributions use lab seconds.
m, c, E, T = sp.symbols("m c E T", positive=True)
gamma = E/(m*c**2)
X = m*c**2/E
equal((T/gamma)/T, X)
equal((m*c**2*T/gamma)/(E*T), X**2)
equal((T/gamma)**2, (m*c**2*T/gamma)*T/E)

# F02. Algebra on a < r <= u <= b. A collapsed band uses a single atom.
a, b, q, r, x = sp.symbols("a b q r x", positive=True)
u = (q-a*r)/(r-a)
p = (r-a)/(u-a)
equal(u-r, (q-r**2)/(r-a))
equal(b-u, ((a+b)*r-a*b-q)/(r-a))
equal(a+p*(u-a), r)
equal(a**2+p*(u**2-a**2), q)
floor = (q+a*b)/(a+b)
equal(floor.subs(q, a**2), a)
equal(floor.subs(q, b**2), b)
equal(u.subs(r, floor), b)
equal(u.subs(r, sp.sqrt(q)), sp.sqrt(q))
equal((x-a)*(b-x), (a+b)*x-a*b-x**2)

# F03. Hermite majorant and its contacts, valid for a < z < 1.
z = sp.symbols("z", positive=True)
A, B = h(a), h(z)
slope = B.diff(z)
P = B+slope*(x-z)+(A-B-slope*(a-z))*(x-z)**2/(a-z)**2
equal(P.subs(x, a), A)
equal(P.subs(x, z), B)
equal(P.diff(x).subs(x, z), slope)
equal(P.diff(x, 3), 0)
equal(h(x).diff(x, 3), -3*x/(1-x**2)**sp.Rational(5, 2))
weight = (q-a**2)/(z**2-a**2)
W = A-(q-a**2)/(A+B)
equal(A+weight*(B-A), W)
equal(W.subs(z, sp.sqrt(q)), sp.sqrt(1-q))
equal(W.subs(z, 1), (1-q)/A)  # forced endpoint support, a < 1

# F04. The active inverse uses H>=0, d<A and q>a^2.
d, H = sp.symbols("d H", nonnegative=True)
threshold = (q-a**2)/(A-d)-A
equal(threshold.subs(d, W), B)
equal(W.subs(z, h(H)), A-(q-a**2)/(A+H))
equal(u.subs(r, (q+a*z)/(a+z)), z)
equal(u.diff(r), -(q-a**2)/(r-a)**2)
equal(W.diff(z), -(q-a**2)*z/(B*(A+B)**2))
# Orient a common fraction of each speed class forward, the rest backward.
# W=0 is handled separately by the all-rest witness.
speed = sp.symbols("speed", positive=True)
forward = (1+d/speed)/2
equal(speed*(2*forward-1), d)
equal(forward.subs(d, 0), sp.Rational(1, 2))
equal(forward.subs(d, speed), 1)
equal(h(sp.S.One), 0)

# F05. Same E,T,I and zero net displacement via opposite legs in each class.
R = sp.Rational
lo, fixed, hi = R(1, 7), R(5, 7), sp.S.One
equal((lo**2+hi**2)/2, fixed**2)
equal((lo+hi)/2, R(4, 7))
require((lo+hi)/2 < fixed)
band = {a: lo, b: hi, q: fixed**2}
equal(floor.subs(band), R(4, 7))
# The run record uses d=4/7. Also choose a second cut giving a rational inverse.
require(h(lo)/2 < R(4, 7) < h(fixed))
require(0 < threshold.subs(band).subs(d, R(4, 7)) < h(fixed))
cut = W.subs(band).subs(z, R(4, 5))
equal(threshold.subs(band).subs(d, cut), R(3, 5))
equal(u.subs(band).subs(r, R(51, 77)), R(4, 5))
require(h(lo)/2 < cut < h(fixed))
require(R(4, 7) < R(51, 77) < fixed)
# A zero requested displacement has a negative threshold here. Squaring
# it would incorrectly discard the realizable mixture containing rest.
require(threshold.subs(band).subs(d, 0) < 0)

print("R179 F01–F05: fixed-energy moments, majorant, inversion and displacement cut PASS")

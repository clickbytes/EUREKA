"""Exact checks for F03."""
import sympy as sp
from common import x, zero, defects

I = sp.I
# converse, both directions on an example: causal satisfies, anticausal violates
assert all(zero(d) for d in defects(1 / (1 - I * x) ** 2))
assert not zero(defects(1 / (1 + I * x) ** 2)[0])

# gain medium F=3
eps = 1 - 3 / (1 - x**2 - I * x)
assert zero(eps - (x - I) * (x + 2 * I) / (x**2 + I * x - 1))
z = sp.symbols("z")
assert all(sp.im(r) < 0 for r in sp.solve(z**2 + I * z - 1))      # poles of chi: material stable
assert eps.subs(x, I) == 0 and sp.diff(eps, x).subs(x, I) != 0
# same structure with rational poles (w0=5, G=6, F=32): zero of eps still at i, chi obeys the relations
e2 = 1 - 32 / (25 - x**2 - 6 * I * x)
assert e2.subs(x, I) == 0 and all(zero(d) for d in defects(e2, const=1))

# weak gain F=1/2: eps zeros in the lower half plane
assert all(sp.im(r) < 0 for r in sp.solve(z**2 + I * z - sp.Rational(1, 2)))

# Routh column of s^4 + g s^3 + (w0^2-F+q)s^2 + q g s + q w0^2
g, q, F, w0, s = sp.symbols("g q F w0 s", positive=True)
assert zero(sp.numer(sp.together((s**2 * (1 - F / (w0**2 + s**2 + g * s)) + q))) -
            sp.expand(s**4 + g * s**3 + (w0**2 - F + q) * s**2 + q * g * s + q * w0**2))
a4, a3, a2, a1, a0 = 1, g, w0**2 - F + q, q * g, q * w0**2
b1 = sp.simplify((a3 * a2 - a4 * a1) / a3)
c1 = sp.simplify((b1 * a1 - a3 * a0) / b1)
assert zero(b1 - (w0**2 - F)) and zero(c1 + q * g * F / (w0**2 - F))

# omega chi_r bounded: example kernel with a jump
y = sp.symbols("y", positive=True)
assert sp.limit(sp.I * y / (1 - sp.I * sp.I * y), y, sp.oo) == I

# CHI countermodel: speed^2/c^2 = 1/(1-a) > 1
a = sp.Rational(1, 2)
assert 1 / (1 - a) > 1 and 1 - a > 0

# drifting medium, d_t (E, cB, p) = M d_x (E, cB, p) + lower order: block triangular, speeds +-c and v
lam, c, v = sp.symbols("lam c v", positive=True)
M = sp.Matrix([[0, c, v], [c, 0, 0], [0, 0, -v]])
assert sp.expand((lam * sp.eye(3) - M).det() - (lam - c) * (lam + c) * (lam + v)) == 0   # d_t U = M d_x U: speed = -eigenvalue
# first order: at c=1, v=2, t=1, x=3/2 (ahead of light) the source segment has positive length
X, T, V = sp.Rational(3, 2), 1, 2
lo, hi = (X - T) / (V - 1), min((X + T) / (V + 1), T)
assert X > T and lo == sp.Rational(1, 2) and hi == sp.Rational(5, 6) and hi > lo

# passive: no zeros of eps, Im(om eps) >= Im om (Lorentzian)
p, b, nu, x0, G = sp.symbols("p b nu x0 G", positive=True)
om = p + I * b
extra = sp.together(sp.im(sp.expand_complex(om * nu / (x0**2 - om**2 - I * G * om))))
num = sp.expand(sp.numer(sp.factor(extra)))
assert all(k > 0 for k in sp.Poly(num, p, b, nu, x0, G).coeffs())
# after review: sgn kernel obeys both conductor relations at w != 0 and is acausal
assert all(zero(d) for d in defects(I / x, dc=1))
eta = sp.symbols("eta", positive=True)
ft = (1 / (eta - I * x) - 1 / (eta + I * x)) / 2        # transform of sgn(t)/2 e^{-eta|t|}
assert zero(sp.limit(sp.cancel(ft), eta, 0) - I / x)
assert zero(I / (x + I * eta) - (I * x / (x**2 + eta**2) + eta / (x**2 + eta**2)))   # pole read as 1/(w+i0)
print("F03 ok")

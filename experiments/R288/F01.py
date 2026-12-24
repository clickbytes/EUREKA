"""F01 exact checks: partial waves at finite radius, sum rule, law of cosines."""
import sympy as sp

r, k = sp.symbols('r k', positive=True)
x = k * r
u = sp.symbols('u')
L = 2


def h_out(l):
    """Outgoing spherical Hankel function of x=kr (closed form)."""
    return {0: -sp.I * sp.exp(sp.I * x) / x,
            1: -sp.exp(sp.I * x) * (x + sp.I) / x**2,
            2: sp.I * sp.exp(sp.I * x) * (x**2 + 3 * sp.I * x - 3) / x**3}[l]


def h_in(l):
    return h_out(l).subs(sp.I, -sp.I)


# S_l inside the unit disc: elastic, absorbing, and partly absorbing
S = [sp.Rational(3, 5) + sp.Rational(4, 5) * sp.I, sp.Rational(1, 3) - sp.I / 4, 0]

flux = 0
for l in range(L + 1):
    R = sp.I**l * (2 * l + 1) * (h_in(l) + S[l] * h_out(l)) / 2
    Rc = sp.I**(-l) * (2 * l + 1) * (h_out(l) + sp.conjugate(S[l]) * h_in(l)) / 2
    cur = (Rc * R.diff(r) - R * Rc.diff(r)) / (2 * sp.I)
    flux += 4 * sp.pi * r**2 * cur / (2 * l + 1)
flux = sp.simplify(sp.expand(flux))

s_sc = sp.pi / k**2 * sum((2 * l + 1) * sp.expand((1 - S[l]) * sp.conjugate(1 - S[l])) for l in range(L + 1))
s_abs = sp.pi / k**2 * sum((2 * l + 1) * (1 - sp.expand(S[l] * sp.conjugate(S[l]))) for l in range(L + 1))
f0 = sum((2 * l + 1) * (S[l] - 1) / (2 * sp.I * k) * sp.legendre(l, 1) for l in range(L + 1))
assert sp.simplify(flux + k * s_abs) == 0                      # radius independent
assert sp.simplify(s_sc + s_abs - 4 * sp.pi / k * sp.im(sp.expand(f0))) == 0
# control: the scattered part alone does not equal the forward value here
assert sp.simplify(s_sc - 4 * sp.pi / k * sp.im(sp.expand(f0))) != 0

# direct |f|^2 integral
fu = sum((2 * l + 1) * (S[l] - 1) / (2 * sp.I * k) * sp.legendre(l, u) for l in range(L + 1))
fuc = fu.subs(sp.I, -sp.I)
assert sp.simplify(2 * sp.pi * sp.integrate(sp.expand(fu * fuc), (u, -1, 1)) - s_sc) == 0

# leading boundary term of the integration by parts, checked on polynomials
kr = sp.symbols('kr', positive=True)
for h in (1 + u, (1 + u) * u**2, (1 + u) * (3 + 2 * u - u**3)):
    exact = sp.integrate(h * sp.exp(sp.I * kr * (1 - u)), (u, -1, 1))
    lead = sp.I / kr * (h.subs(u, 1) - h.subs(u, -1) * sp.exp(2 * sp.I * kr))
    rest = sp.integrate(h.diff(u) * sp.exp(sp.I * kr * (1 - u)), (u, -1, 1))
    assert sp.simplify(sp.expand(exact - lead + sp.I / kr * rest)) == 0
    # the rest is again of order 1/kr: one more integration by parts
    lead2 = sp.I / kr * (h.diff(u).subs(u, 1) - h.diff(u).subs(u, -1) * sp.exp(2 * sp.I * kr))
    rest2 = sp.integrate(h.diff(u, 2) * sp.exp(sp.I * kr * (1 - u)), (u, -1, 1))
    assert sp.simplify(sp.expand(rest - lead2 + sp.I / kr * rest2)) == 0

# law of cosines: |a-b|^2 + (|b|^2-|a|^2) = 2 Re<b, b-a>, any a (no linearity, no norm premise)
ar = sp.symbols('a0:3', real=True); ai = sp.symbols('c0:3', real=True)
br = sp.symbols('b0:3', real=True); bi = sp.symbols('d0:3', real=True)
a = [p + sp.I * q for p, q in zip(ar, ai)]
b = [p + sp.I * q for p, q in zip(br, bi)]
n2 = lambda v: sum(sp.expand(z * sp.conjugate(z)) for z in v)
cross = sum(sp.expand(sp.conjugate(bb) * (bb - aa)) for aa, bb in zip(a, b))
assert sp.expand(n2([p - q for p, q in zip(a, b)]) + n2(b) - n2(a) - 2 * sp.re(cross)) == 0
print('F01 PASS')

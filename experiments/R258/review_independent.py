"""Independent exact checks for the R258 review. No author code is imported; no shared file is read."""
import sympy as sp

x = sp.symbols("x", real=True)
z = sp.symbols("z")
I = sp.I
t, tau = sp.symbols("t tau", positive=True)


def zero(e):
    return sp.simplify(sp.cancel(sp.together(e))) == 0


def causal_decaying(chi):
    """Rational chi obeys the unsubtracted relations iff it decays and every pole has Im < 0."""
    num, den = sp.fraction(sp.cancel(sp.together(chi.subs(x, z))))
    roots = sp.roots(sp.Poly(den, z))
    assert sum(roots.values()) == sp.degree(den, z)
    return sp.degree(num, z) < sp.degree(den, z) and all(sp.im(r) < 0 for r in roots)


assert causal_decaying(1 / (1 - I * x))
assert not causal_decaying(1 / (1 + x**2))                       # two-sided kernel

# Finding 1: exp(-i m Om t) multiplying a convolution shifts the spectrum to w - m Om
w = sp.symbols("w", real=True)
g = sp.exp(-tau)
conv = sp.integrate(sp.simplify(g * (t - tau) * sp.exp(-(t - tau))), (tau, 0, t))
assert zero(conv - t**2 * sp.exp(-t) / 2)
s = sp.symbols("s")
lap = sp.laplace_transform(conv, t, s, noconds=True)
P = lap.subs(s, -I * (w - 1))                                    # m Om = 1
product = lambda u: (1 / (1 - I * u)) * (1 / (1 - I * u) ** 2)    # chi_m(u) F(u)
assert zero(P - product(w - 1))
assert not zero(P - product(w + 1))                              # the note's sign

# the probe countermodel
F = (1 + I * x) / (1 - I * x) ** 2
Q = F / (1 - I * x)
X = sp.cancel((Q.subs(x, x + 1) + Q.subs(x, x - 1)) / (2 * F))
assert zero((Q.subs(x, I + 1) + Q.subs(x, I - 1)) / 2 + sp.Rational(11, 125))
assert sp.denom(sp.together(X)).subs(x, I) == 0 and not causal_decaying(X)

# Finding 2: a delta'' part has no absorption and is not a constant; delta' is absorption
chi_of = lambda n: sp.diff(sp.exp(I * x * tau), tau, n).subs(tau, 0) * (-1) ** n
assert zero(chi_of(2) + x**2) and sp.im(chi_of(2)) == 0
assert sp.im(chi_of(1)) != 0

# Finding 3: drifting medium, speeds -eig(M); v < c is nonlocal and not faster than c
c = 1
for v, faster in ((sp.Rational(1, 2), False), (2, True)):
    M = sp.Matrix([[0, c, v], [c, 0, 0], [0, 0, -v]])
    speeds = [-e for e in M.eigenvals()]
    assert set(speeds) == {-1, 1, v}
    assert bool(max(speeds) > c) == faster

# Finding 4: K = tau is not integrable, yet its transform is analytic for Im w > 0
y = sp.symbols("y", positive=True)
assert sp.integrate(tau, (tau, 0, sp.oo)) == sp.oo
assert zero(sp.integrate(tau * sp.exp(-y * tau), (tau, 0, sp.oo)) - 1 / y**2)

# Finding 5: K = (sigma/2) sgn(tau) is acausal; its transform is i sigma/w for w != 0
sig, eta = sp.symbols("sigma eta", positive=True)
ft = sig / 2 * (sp.integrate(sp.exp(-(eta - I * x) * tau), (tau, 0, sp.oo), conds="none")
                - sp.integrate(sp.exp(-(eta + I * x) * tau), (tau, 0, sp.oo), conds="none"))
assert zero(sp.limit(sp.cancel(sp.together(ft)), eta, 0) - I * sig / x)

# Finding 6: sum rule with no passivity and no absolute integrability assumed
# chi = -(k1 + int K'' e^{iwt})/w^2 ; check on a non-passive causal kernel with K(0)=0, K'(0)=1
K = sp.exp(-tau) * sp.sin(2 * tau) / 2
assert K.subs(tau, 0) == 0 and sp.diff(K, tau).subs(tau, 0) == 1
chi = 1 / ((1 - I * x) ** 2 + 4)
K2 = sp.laplace_transform(sp.diff(K, tau).diff(tau), tau, s, noconds=True)
assert zero(chi + (1 + K2.subs(s, -I * x)) / x**2)
# int_0^X sin(x tau)/x dx = Si(X tau), and Si -> pi/2, so the limit is -(pi/2) int K'' = (pi/2) K'(0)
u = sp.symbols("u", positive=True)
assert zero(sp.diff(sp.Si(u * tau), u) - sp.sin(u * tau) / u)
assert sp.limit(sp.Si(u), u, sp.oo) == sp.pi / 2
xi = sp.cancel(x * (chi - sp.conjugate(chi)) / (2 * I))
assert zero(sp.integrate(sp.apart(xi.subs(x, u), u), (u, 0, sp.oo)) - sp.pi / 2)

# Finding 8: Re chi fixed by Im chi only up to a real even polynomial (real kernel)
a, b = sp.symbols("a b", real=True)
poly = a + b * x**2
assert sp.im(poly) == 0 and zero(poly.subs(x, -x) - poly)

# F02: conductor
drude = -4 / (x**2 + 3 * I * x)
dc = sp.Rational(4, 3)
assert causal_decaying(drude - I * dc / x)
assert not causal_decaying(drude)                                # pole on the axis

# F03: gain zero, Routh count, one instance
eps = 1 - 3 / (1 - x**2 - I * x)
assert eps.subs(x, I) == 0 and sp.diff(eps, x).subs(x, I) != 0
assert causal_decaying(eps - 1)
roots = sp.Poly(z**4 + z**3 + (1 - sp.Rational(1, 2) + 1) * z**2 + z + 1, z).nroots()
assert sum(1 for r in roots if sp.re(r) > 0) == 2
# front estimate: n^2 - eps_inf = chi_r, so w (n - sqrt(eps_inf)) = w chi_r/(n + sqrt(eps_inf))
n, e = sp.symbols("n e", positive=True)
assert zero((n - sp.sqrt(e)) - (n**2 - e) / (n + sp.sqrt(e)))

# F04: parametric power at Om = 2 w, w = 1
ph, bb, cr, ci, s_ = sp.symbols("ph bb cr ci s_", real=True)
resp = cr * sp.cos(s_ + ph) + ci * sp.sin(s_ + ph)               # Re[(cr+i ci) e^{-i(s+ph)}]
p = (1 + bb * sp.cos(2 * s_)) * resp
integrand = sp.expand((sp.cos(s_ + ph) * sp.diff(p, s_)).rewrite(sp.exp))
mean = sp.integrate(integrand, (s_, 0, 2 * sp.pi)) / (2 * sp.pi)
claim = (ci + bb / 2 * (cr * sp.sin(2 * ph) - ci * sp.cos(2 * ph))) / 2
assert sp.simplify(sp.expand((mean - claim).rewrite(sp.cos))) == 0

# F04: cubic response and inverse permittivity
H = 1 / (1 - I * x)
D = H * H * sp.conjugate(H)
assert not causal_decaying(D)
inv = -3 / (1 - x**2 - I * x)
assert causal_decaying(inv) and not causal_decaying(sp.cancel(1 / (1 + inv) - 1))
# Second round
# cone series: Green function sign, G = -(c/2) theta(ct-|x|); integrated over x it must give delta(t)
T, cc, sg = sp.symbols("T cc sg", positive=True)
mass = -(cc / 2) * 2 * cc * T                                    # int G dx for T > 0
assert mass == -cc**2 * T and -sp.diff(mass, T) / cc**2 == 1     # jump of the first derivative is 1
# int |H| dx <= c^2 C int_0^t (t-s) e^{sg s} ds is finite, and the iterates are bounded by (M t)^n / n!
S = sp.symbols("S", positive=True)
bound = sp.integrate((T - S) * sp.exp(sg * S), (S, 0, T))
assert zero(bound - (sp.exp(sg * T) - 1 - sg * T) / sg**2)
# a nonlocal member of the class: (tau^2 - x^2)^3 e^{-tau} in |x| <= tau (c = 1)
y = sp.symbols("y", real=True)
Kc = (tau**2 - y**2) ** 3 * sp.exp(-tau)
for d in (0, 1, 2):
    assert sp.diff(Kc, tau, d).subs(y, tau).simplify() == 0      # C^2 across the cone
assert Kc.subs({tau: 0, y: 0}) == 0 and sp.diff(Kc, tau).subs({tau: 0, y: 0}) == 0

# sum rule, real response: a complex addition with K(0+)=K'(0+)=0 changes the integral by -b
extra = i_part = 2 * (1 - 3 * x**2) / (1 + x**2) ** 3           # Im chi per b for K = i b tau^2 e^{-tau}
assert zero(sp.expand_complex(sp.re(sp.expand(2 * (1 + I * x) ** 3))) / (1 + x**2) ** 3 - i_part)
assert sp.integrate(sp.apart(u * extra.subs(x, u), u), (u, 0, sp.oo)) == -1
print("PASS R258 review")

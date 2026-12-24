"""R290 reviewer: independent exact checks. Imports no author code and reads no register."""
import sympy as sp

t, s = sp.symbols("t s", positive=True)
E = sp.symbols("E", positive=True)
G, c = sp.symbols("G c", positive=True)
I = sp.I

# 1. Classical: S = indicator{t=0} obeys the product rule and is not exp(-Gt) for finite G,
#    so a non-triviality premise is used.
ind = lambda u: 1 if u == 0 else 0
for x in (0, 1, sp.Rational(1, 2)):
    for y in (0, 2, sp.Rational(1, 3)):
        assert ind(x + y) == ind(x) * ind(y)

# 2. Cell theorem, exact example with a floor: H = E on L^2(exp(-E) dE), psi = 1,
#    cell spanned by Laguerre polynomials L_0..L_{N-1}.
def amp(k):
    poly = sp.Poly(sp.laguerre(k, E), E)
    q = 1 + I * t
    return sum(co * sp.factorial(m) / q**(m + 1) for (m,), co in poly.terms())

for k in range(4):
    assert sp.simplify(amp(k) - (I * t)**k / (1 + I * t)**(k + 1)) == 0
for N in (1, 2, 3):
    p = sum(t**(2 * k) / (1 + t**2)**(k + 1) for k in range(N))
    assert sp.simplify(p - (1 - (t**2 / (1 + t**2))**N)) == 0
    assert sp.limit(t**2 * p, t, sp.oo) == N            # power tail
    assert sp.limit(p * sp.exp(t / 10), t, sp.oo) == sp.oo  # no exponential bound

# 3. Exact exponential survival in a two-state cell while the amplitude <psi|U psi>
#    does not factorise (two shift-model copies with different centres).
a = lambda u: sp.exp(-u / 2) * (1 + sp.exp(-I * u)) / 2
p2 = (sp.exp(-t) + sp.exp(-t)) / 2
assert p2 == sp.exp(-t)
assert abs(sp.N(a(sp.pi) - a(sp.pi / 2)**2, 30)) > sp.Rational(1, 10)

# 4. Middle-range bound, own check on K = exp(-tau), g^2 = 3/16.
g2 = sp.Rational(3, 16)
r = sp.Rational(1, 2)
ex = sp.Rational(3, 2) * sp.exp(-(1 - r) * t / 2) - sp.Rational(1, 2) * sp.exp(-(1 + r) * t / 2)
assert sp.simplify(ex.diff(t, 2) + ex.diff(t) + g2 * ex) == 0
for x in (sp.Rational(1, 10), 1, 5, 20, 100):
    err = abs(sp.N((ex - sp.exp(-g2 * t)).subs(t, x), 60))
    assert err <= g2 * (1 + g2 * x)
# the bound is absolute only: the relative error tends to 1
assert sp.limit(ex * sp.exp(g2 * t), t, sp.oo) == 0
# a linear threshold J = E exp(-E) gives |K| = 1/(1+tau^2): m1 diverges
u = sp.symbols("u", positive=True)
assert sp.limit(sp.integrate(u / (1 + u**2), (u, 0, t)), t, sp.oo) == sp.oo

# 5. A floor with infinite mean does not by itself give a linear start:
#    density (1/2)(1+E)^(-3/2). 1-Re a ~ (1/2) sqrt(t) * integral below.
assert sp.integrate((1 + E)**sp.Rational(-3, 2) / 2, (E, 0, sp.oo)) == 1
y = sp.symbols("y", positive=True)
# integral (1-cos y) y^(-3/2) = [by parts] 2 * integral sin y / sqrt(y)
J = 2 * sp.integrate(2 * sp.sin(u**2), (u, 0, sp.oo))
assert sp.simplify(J - sp.sqrt(2 * sp.pi)) == 0
# cut Lorentzian start rate N G/2 equals G when the centre sits on the floor
w0 = sp.symbols("w0", nonnegative=True)
Nn = 1 / (1 - sp.atan(G / (2 * w0)) / sp.pi)
assert sp.limit(Nn.subs(G, 1), w0, 0, "+") == 2
assert sp.limit(Nn.subs(G, 1), w0, sp.oo) == 1

# 6. Date dependence with a finite mean energy.
th = sp.sqrt(G * t)
psi = sp.Matrix([sp.cos(th), sp.sin(th)])
perp = sp.Matrix([-sp.sin(th), sp.cos(th)])
sy = sp.Matrix([[0, -I], [I, 0]])
Lam = c / t
H = th.diff(t) * sy + Lam * perp * perp.T
assert (I * psi.diff(t) - H * psi).applyfunc(sp.simplify) == sp.zeros(2, 1)
p0 = sp.Matrix([1, 0])
mean = sp.simplify((p0.T * H * p0)[0])
assert sp.simplify(mean - Lam * sp.sin(th)**2) == 0
assert sp.limit(mean, t, 0, "+") == c * G
low = (Lam - sp.sqrt(Lam**2 + 4 * th.diff(t)**2)) / 2
assert sp.limit(low, t, 0, "+") == -G / (4 * c)          # bounded below
assert sp.series(sp.cos(th)**2, t, 0, 2).removeO() == 1 - G * t
# the author's model (no Lam term): |H| = theta' in every state, which diverges
tha = sp.acos(sp.exp(-G * t / 2))
assert sp.limit(tha.diff(t).subs(G, 1), t, 0, "+") == sp.oo

# 7. Discrete steps with bounded H: exact geometric decay for every n (bilateral shift,
#    psi_m = sqrt(1-q) q^(m/2), m >= 0).
q = sp.Rational(1, 3)
m = sp.symbols("m", integer=True, nonnegative=True)
for n in range(5):
    ov = sp.summation((1 - q) * q**m * q**sp.Rational(n, 2), (m, 0, sp.oo))
    assert sp.simplify(ov - q**sp.Rational(n, 2)) == 0

# Second round.
# 8. g^2 m1 << 1 does not give the window 2 ln(1/(g^2 m1)). Band E^2 exp(-E): m0 = m1 = 2.
g = sp.Rational(1, 100)
def delta(w, x):
    Gam = 2 * sp.pi * g**2 * w**2 * sp.exp(-w)
    return 2 * g**2 * (1 + 2 * g**2 * x / Gam)
assert 17 < sp.N(2 * sp.log(1 / (2 * g**2))) < 18
assert sp.N(delta(20, 1)) > 1                      # no window at all
assert sp.N(delta(10, 12) - sp.exp(-6)) > 0        # ends before Gamma t = 12
d1 = delta(1, 1)                                   # the quoted example at w0 = 1
assert sp.N(d1 * (2 * sp.exp(-sp.Rational(1, 2)) + d1)) < sp.Rational(5, 10**4)

# 9. Dark-state limit: the level shift stays at fixed x = Gamma t.
#    a -> (1 + exp(-x (1 + i k)))/2 with k = Im Z / Re Z.
x, k = sp.symbols("x k", real=True)
ab = sp.exp(-x) * (sp.cos(x * k) - I * sp.sin(x * k))
mod2 = sp.expand((1 + ab) * (1 + sp.conjugate(ab))) / 4
gap = mod2 - ((1 + sp.exp(-x)) / 2)**2
assert sp.simplify(gap - sp.exp(-x) * (sp.cos(k * x) - 1) / 2) == 0
# for E^2 exp(-E) at w0 = 1: Im Z = -(2 - Ei(1)/e), not zero
assert sp.simplify(E**2 / (E - 1) - (E + 1) - 1 / (E - 1)) == 0
assert sp.N(2 - sp.Ei(1) / sp.E) > 1

# 10. SDC on the amplitude route: a stationary state factorises and does not decay.
w = sp.symbols("w", real=True)
st = lambda u: sp.exp(-I * w * u)
assert sp.simplify(st(t + s) - st(t) * st(s)) == 0 and sp.simplify(sp.Abs(st(t))) == 1

print("PASS R290 review")

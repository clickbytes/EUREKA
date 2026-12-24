"""R223/F04: wave action identities, exact."""
import sympy as sp

a, c, w, V, mu, g, B = sp.symbols("a c w V mu g B", positive=True)
kx = sp.symbols("k", real=True)
t, x, th = sp.symbols("t x theta", real=True)
A, Ac, C, Cc, w1, w2 = sp.symbols("A Ac C Cc w1 w2")


def densities(f, fc, quartic=0):
    ft, fct, fx, fcx = f.diff(t), fc.diff(t), f.diff(x), fc.diff(x)
    e = a * (ft * fct / c**2 + fx * fcx + mu**2 * f * fc + quartic * (f * fc) ** 2)
    p = -a * (fct * fx + ft * fcx) / c**2
    j = sp.I * a * (fc * ft - fct * f) / c**2
    return [sp.simplify(sp.powsimp(sp.expand(z), deep=True)) for z in (e, p, j)]


phase = sp.exp(sp.I * (kx * x - w * t))
on = {mu: sp.sqrt(w**2 / c**2 - kx**2)}
e, p, j = densities(A * phase, Ac / phase)
assert sp.simplify(e.subs(on) - w * j) == 0
assert sp.simplify(p - kx * j) == 0
assert sp.simplify(e - w * j) != 0  # negative control: off shell

# nonlinear: E = J w - a g V |A|^4
shell = {mu: sp.sqrt(w**2 / c**2 - kx**2 - 2 * g * A * Ac)}
e, p, j = densities(A * phase, Ac / phase, g)
assert sp.simplify(e.subs(shell) - w * j + a * g * (A * Ac) ** 2) == 0
assert sp.simplify(p - kx * j) == 0
s = sp.symbols("s", positive=True)
ws = c * sp.sqrt(kx**2 + mu**2 + 2 * g * s)
E = a * s * (ws**2 / c**2 + kx**2 + mu**2) + a * g * s**2
J = 2 * a * ws * s / c**2
assert sp.simplify(E.diff(s) - ws * J.diff(s)) == 0

# two branches at the same k: cross terms cancel
W = c * sp.sqrt(kx**2 + mu**2)
m1 = sp.exp(sp.I * (kx * x - W * t))
m2 = sp.exp(sp.I * (kx * x + W * t))
full = densities(A * m1 + C * m2, Ac / m1 + Cc / m2)
one, two = densities(A * m1, Ac / m1), densities(C * m2, Cc / m2)
for F, G, H in zip(full, one, two):
    assert sp.simplify(F - G - H) == 0

# general quadratic first-order Lagrangian: two real fields, 1+1
u = sp.symbols("u0:6")  # f1, f2, f1_t, f2_t, f1_x, f2_x
U = sp.Matrix(u)
M = sp.Matrix(6, 6, lambda i, j_: sp.Symbol(f"M{min(i, j_)}{max(i, j_)}"))
L = (U.T * M * U)[0] / 2
B1r, B1i, B2r, B2i = sp.symbols("b1r b1i b2r b2i")
co, si = sp.symbols("co si")
f = [B1r * co - B1i * si, B2r * co - B2i * si]
df = [-B1r * si - B1i * co, -B2r * si - B2i * co]
val = dict(zip(u, f + [-w * z for z in df] + [kx * z for z in df]))


def avg(z):
    """Exact average of a quadratic form in cos, sin."""
    poly = sp.Poly(sp.expand(z), co, si)
    table = {(2, 0): sp.Rational(1, 2), (0, 2): sp.Rational(1, 2), (1, 1): 0}
    return sum(co_ * table[mon] for mon, co_ in poly.terms())


pi = [L.diff(u[2]).subs(val), L.diff(u[3]).subs(val)]
Lv = L.subs(val)
Jg = -avg(pi[0] * df[0] + pi[1] * df[1])
Eg = avg(pi[0] * (-w * df[0]) + pi[1] * (-w * df[1]) - Lv)
Pg = -avg(pi[0] * kx * df[0] + pi[1] * kx * df[1])
assert sp.expand(Eg - (w * Jg - avg(Lv))) == 0
assert sp.expand(Pg - kx * Jg) == 0
# on shell <L> = 0: <L> is half the amplitude contraction of the linear equations
grad = [avg(Lv).diff(z) for z in (B1r, B1i, B2r, B2i)]
euler = sum(z * d for z, d in zip((B1r, B1i, B2r, B2i), grad)) / 2
assert sp.expand(euler - avg(Lv)) == 0

# real field
e = a / 2 * B**2 * ((w**2 / c**2 + kx**2) / 2 + (w**2 / c**2 - kx**2) / 2)
Jr = a * B**2 * w / (2 * c**2)
assert sp.simplify(e - w * Jr) == 0
# sums of modes: two gyroscopic fields, L = |dz/dt|^2/2 - |dz/dx|^2/2 - s|z|^2/2 - h (f1 df2/dt - f2 df1/dt)
X, T = sp.symbols("X T")  # X = e^{ix}, T = e^{it}
Dt = lambda z: sp.I * T * z.diff(T)
Dx = lambda z: sp.I * X * z.diff(X)


def mode_sum(h, s, modes):
    """modes: (k, w) solving w^2 + 2 h w = k^2 + s for z = f1 + i f2 = e^{i(kx - wt)}."""
    fields, data = [0, 0], []
    for n, (k_, w_) in enumerate(modes):
        assert w_**2 + 2 * h * w_ == k_**2 + s
        sg = 1 if w_ > 0 else -1  # real representative with positive frequency
        amp, camp = sp.symbols(f"d{n}"), sp.symbols(f"e{n}")
        phase_ = X ** (sg * k_) * T ** (-sg * w_)
        pol = (sp.Rational(1, 2), -sp.I * sg / 2)  # f1, f2 of z = e^{i sg theta}
        u_ = [amp * p_ * phase_ for p_ in pol]
        ub = [camp * sp.conjugate(p_) / phase_ for p_ in pol]
        fields = [f_ + a_ + b_ for f_, a_, b_ in zip(fields, u_, ub)]
        data.append((sg * k_, sg * w_, u_, ub))
    return fields, data


def momenta(f, h):
    return [Dt(f[0]) + h * f[1], Dt(f[1]) - h * f[0]]


def box(z):
    """Average over a 2 pi box: keep terms of zero wavenumber."""
    return sum(term for term in sp.Add.make_args(sp.expand(z)) if not term.has(X))


for h_, s_, modes in ((4, 9, [(0, 1), (0, -9), (12, 9), (12, -17)]), (5, -9, [(0, -1), (0, -9)])):
    f, data = mode_sum(h_, s_, modes)
    pi_ = momenta(f, h_)
    ft = [Dt(z) for z in f]
    fx = [Dx(z) for z in f]
    lag = sum(a_**2 for a_ in ft) / 2 - sum(a_**2 for a_ in fx) / 2 - s_ * sum(a_**2 for a_ in f) / 2
    lag -= h_ * (f[0] * ft[1] - f[1] * ft[0])
    Etot = box(sum(a_ * b_ for a_, b_ in zip(pi_, ft)) - lag)
    Ptot = box(-sum(a_ * b_ for a_, b_ in zip(pi_, fx)))
    Js, E_sum, P_sum = [], 0, 0
    for k_, w_, u_, ub in data:
        pu, pb = momenta(u_, h_), momenta(ub, h_)
        Jn = sp.expand(-sp.I * sum(u_[a_] * pb[a_] - ub[a_] * pu[a_] for a_ in (0, 1)))
        assert not Jn.has(T) and not Jn.has(X)
        Js.append(Jn)
        E_sum += w_ * Jn
        P_sum += k_ * Jn
    assert sp.expand(Etot - E_sum) == 0 and sp.expand(Ptot - P_sum) == 0
    assert sp.expand(Etot - data[0][1] * sum(Js)) != 0  # negative control: no single frequency
    if s_ < 0:  # a negative-energy mode: J < 0 with w > 0
        d0, e0 = sp.symbols("d0 e0")
        assert data[0][1] > 0 and Js[0].subs({d0: 1, e0: 1}) < 0
print("PASS R223 F04")

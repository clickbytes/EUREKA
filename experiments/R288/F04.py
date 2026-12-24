"""F04 exact checks of the once-subtracted forward relation by residues."""
import sympy as sp

x = sp.symbols('x')
c = 1


def pv_half_line(num, den_factors, real_poles):
    """P int_0^oo of an even rational function num/prod(x-p), by residues."""
    poles = den_factors + real_poles + [-p for p in real_poles]
    total = 0
    for p in poles:
        rest = num.subs(x, p)
        for q in poles:
            if q != p:
                rest /= (p - q)
        if p in real_poles or -p in real_poles:
            total += sp.pi * sp.I * rest
        elif sp.im(p) > 0:
            total += 2 * sp.pi * sp.I * rest
    return sp.nsimplify(0) + sp.radsimp(sp.together(total / 2))


# Abraham-Lorentz: r=1, tau=1 (units with tau0 = 2r/3c -> c = 2r/(3 tau0))
r, tau = sp.Integer(1), sp.Integer(1)
cc = 2 * r / (3 * tau)
F = lambda w: -r / (1 + sp.I * w * tau)
for w in (sp.Integer(1), sp.Integer(2), sp.Rational(1, 3)):
    sig = sp.simplify(4 * sp.pi * cc / w * sp.im(F(w)))
    assert sp.simplify(sig - sp.Rational(8, 3) * sp.pi * r**2 / (1 + w**2 * tau**2)) == 0   # optical theorem
    # sigma(x) = (8 pi r^2/3)/((x - i)(x + i))
    integral = pv_half_line(sp.Rational(8, 3) * sp.pi * r**2, [sp.I, -sp.I], [w])
    rhs = sp.simplify(F(0) + w**2 / (2 * sp.pi**2 * cc) * integral)
    assert sp.simplify(rhs + r * (1 + 2 * w**2) / (1 + w**2)) == 0
    assert sp.simplify(rhs - sp.re(F(w))) != 0                      # causal relation fails

# causal oscillator, omega0 = 5, gamma = 6: poles +-4 - 3i
w0, g, r = 5, 6, sp.Integer(1)
F = lambda w: r * w**2 / (w0**2 - w**2 - sp.I * g * w)
poles = [4 + 3 * sp.I, 4 - 3 * sp.I, -4 + 3 * sp.I, -4 - 3 * sp.I]
for w in (sp.Integer(1), sp.Integer(5), sp.Integer(7)):
    # sigma(x) = 4 pi r g x^2 / prod(x - pole)
    integral = pv_half_line(4 * sp.pi * r * g * x**2, poles, [w])
    rhs = sp.simplify(F(0) + w**2 / (2 * sp.pi**2 * c) * integral)
    assert sp.simplify(rhs - sp.re(F(w))) == 0, (w, rhs, sp.re(F(w)))
    # control without growth bound: F + a w^2 keeps Im F and breaks the relation
    F2 = F(w) + sp.Rational(1, 7) * w**2
    assert sp.im(F2 - F(w)) == 0 and sp.simplify(rhs - sp.re(F2)) != 0

# black disk: constant sigma, P int dx/(x^2 - w^2) = 0
w = sp.Integer(3)
assert sp.simplify(pv_half_line(sp.Integer(1), [], [w])) == 0

# slab integral with convergence factor
k, d, eps, s = sp.symbols('k d eps s', positive=True)
prim = sp.exp((sp.I * k - eps) * s) / (sp.I * k - eps)
val = -2 * sp.pi * prim.subs(s, d)
assert sp.simplify(val.subs(eps, 0) - 2 * sp.pi * sp.I * sp.exp(sp.I * k * d) / k) == 0

# free charge: chi = 4 pi N c^2 F/w^2 with F=-r_e is -wp^2/w^2
q, m, e0, c_, N = sp.symbols('q m e0 c N', positive=True)
re_ = q**2 / (4 * sp.pi * e0 * m * c_**2)
assert sp.simplify(4 * sp.pi * N * c_**2 * re_ - N * q**2 / (e0 * m)) == 0
# LRS: cubic causal response, F = 3 H |H|^2, pole in the upper half plane
s2 = sp.symbols('s2')     # s2 = x^2
partial = 1 / (1 + s2)**2 / (x**2 - s2) - 1 / (1 + s2)**2 / (1 + x**2) - 1 / (1 + s2) / (1 + x**2)**2
assert sp.simplify(partial - 1 / ((1 + x**2)**2 * (x**2 - s2))) == 0
# P int_0^oo dx/(x^2-w^2) = 0
I = -(1 / (1 + s2)**2) * sp.integrate(1 / (1 + x**2), (x, 0, sp.oo)) - (1 / (1 + s2)) * sp.integrate(1 / (1 + x**2)**2, (x, 0, sp.oo))
F = lambda w: 3 * (1 + sp.I * w) / (1 + w**2)**2
sig = sp.simplify(4 * sp.pi * c / x * sp.im(sp.expand_complex(F(sp.Symbol('x', real=True)))).subs(sp.Symbol('x', real=True), x))
assert sp.simplify(sig - 12 * sp.pi / (1 + x**2)**2) == 0
rhs = 3 + s2 / (2 * sp.pi**2 * c) * 12 * sp.pi * I
assert sp.simplify(rhs.subs(s2, 1) - sp.Rational(3, 2)) == 0 and sp.re(sp.expand_complex(F(sp.Integer(1)))) == sp.Rational(3, 4)

# REA: F = i/(1-iw) has an odd real part
w = sp.symbols('w', real=True)
reF = sp.re(sp.expand_complex(sp.I / (1 - sp.I * w)))
assert sp.simplify(reF + reF.subs(w, -w)) == 0 and reF.subs(w, 1) != 0
# runaway reading: a kernel on tau >= 0 has the Abraham-Lorentz transform above the pole
t, s3 = sp.symbols('t s3', positive=True)              # omega = i(1+s3), r = tau = 1
lap = sp.integrate(sp.exp(-s3 * t), (t, 0, sp.oo), conds='none')
assert sp.simplify(lap - (-1 / (1 + sp.I * (sp.I * (1 + s3))))) == 0

# inverted damped oscillator: DEC fails, everything else listed holds, box fails
F = lambda z: z**2 / (-2 - z**2 - sp.I * z)
poles = [sp.I, -sp.I, 2 * sp.I, -2 * sp.I]
for w in (sp.Integer(1), sp.Integer(3)):
    # Im F = x^3/((x^2+1)(x^2+4)), c = 1
    integral = pv_half_line(4 * sp.pi * x**2, poles, [w])
    rhs = w**2 / (2 * sp.pi**2) * integral
    assert sp.simplify(rhs - sp.re(sp.expand_complex(sp.radsimp(F(w))))) != 0

# circular polarisation on a magnetised target (lossless line pair)
wp, wm, om = sp.Integer(1), sp.Integer(2), sp.Integer(3)
true = om**2 / ((wp - om) * (wm + om))
box = om**2 * 2 * wp / ((wp + wm) * (wp**2 - om**2))
assert sp.simplify(true - box) != 0

# periodic target at W/2: the same-frequency amplitude depends on the beam phase
phi, mu_ = sp.symbols('phi mu', real=True)
H, Hc = sp.symbols('H Hc')
amp = H + mu_ / 2 * Hc * sp.exp(-2 * sp.I * phi)
assert sp.simplify(amp.subs(phi, 0) - amp.subs(phi, sp.pi / 2)) == mu_ * Hc
print('F04 PASS')

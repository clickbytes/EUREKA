"""R284 F02: exact checks of the countermodels."""
import sympy as sp

g, y, E, T = sp.symbols('gamma y E_M T', positive=True)
sz, sx = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
H = E * sp.cos(g / 2) * sz
assert sp.simplify(H.subs(g, g + 2 * sp.pi) - sx * H * sx) == sp.zeros(2)
assert sp.simplify(H.subs(g, g + 2 * sp.pi) - H) != sp.zeros(2)      # not itself 2 pi periodic
assert sx * sz != sz * sx                                            # U changes parity
I = sp.diff(H[0, 0], g)                                              # fixed parity
assert sp.simplify(I.subs(g, g + 2 * sp.pi) + I) == 0                # antiperiodic
assert sp.simplify(I.subs(g, g + 4 * sp.pi) - I) == 0
assert H.subs(g, sp.pi) == sp.zeros(2)                               # crossing: no unique ground state


def four(F, k):
    return sp.simplify(sp.integrate(sp.expand(F * sp.exp(-sp.I * k * g).rewrite(sp.cos)), (g, 0, 2 * sp.pi)))


# over one common period 4 pi: fixed parity has weight at half frequency, none at f
def four4(F, m):  # harmonic m of gamma/2
    u = sp.symbols('u', real=True)
    G = F.subs(g, 2 * u)
    return sp.simplify(sp.integrate((G * sp.cos(m * u)).rewrite(sp.exp).expand(), (u, 0, 2 * sp.pi))), \
        sp.simplify(sp.integrate((G * sp.sin(m * u)).rewrite(sp.exp).expand(), (u, 0, 2 * sp.pi)))


assert any(c != 0 for c in four4(I, 1))
assert all(c == 0 for c in four4(I, 2))
# thermal (parity relaxed) current is 2 pi periodic
Ith = sp.sin(g / 2) * sp.tanh(E * sp.cos(g / 2) / (2 * T))
assert sp.simplify(Ith.subs(g, g + 2 * sp.pi) - Ith) == 0

# HR1 countermodels
assert sp.integrate(sp.sin(2 * g) * sp.sin(g), (g, 0, 2 * sp.pi)) == 0
assert sp.integrate(sp.sin(g) * sp.sin(g), (g, 0, 2 * sp.pi)) == sp.pi        # control
assert sp.simplify(sp.integrate(sp.sin(g + 2 * sp.pi * y), (y, 0, 1))) == 0
assert sp.simplify(sp.integrate(sp.sin(g + sp.pi * y), (y, 0, 1))) != 0       # half quantum: present

# phase slips in a lead, kappa models
q, V, h, nu, kap = sp.symbols('q V h nu kappa', positive=True)
VJ = V - h * nu / q
assert sp.simplify(q * VJ / h - (q * V / h - nu)) == 0
assert sp.simplify((1 + kap) * q * V / h - q * V / h) != 0

# noise: line position differs from mean winding rate
w0, r, d, t = sp.symbols('omega0 r delta t', real=True)
expo = sp.I * w0 * t + r * t * (sp.exp(sp.I * d) - 1)
line = sp.simplify(sp.im(expo.expand(complex=True)) / t)
assert sp.simplify(line - (w0 + r * sp.sin(d))) == 0
assert (line - (w0 + r * d)).subs({w0: 0, r: 1, d: sp.pi / 2}) != 0
print('F02 ok')

# review corrections
a, s = sp.symbols('a s', real=True)
first = sp.diff(sp.sin(s + a * sp.sin(s / 2)), a).subs(a, 0)        # SST dropped
c = sp.integrate((first * sp.sin(s / 2)).rewrite(sp.exp).expand(), (s, 0, 4 * sp.pi)) / (2 * sp.pi)
assert sp.simplify(c + sp.Rational(1, 2)) == 0
b, wd, w = sp.symbols('b omega_d omega', real=True)                  # SNG dropped
mod = (1 + b * sp.cos(wd * t)) * sp.sin(w * t)
lines = sp.sin(w * t) + b / 2 * (sp.sin((w + wd) * t) + sp.sin((w - wd) * t))
assert sp.simplify((mod - lines).rewrite(sp.exp)) == 0
H1 = E * sp.cos(g / 2) * (sp.cos(g / 2) * sz + sp.sin(g / 2) * sx)     # strictly periodic, levels exchange
assert sp.simplify(H1.subs(g, g + 2 * sp.pi) - H1) == sp.zeros(2)
v = sp.Matrix([sp.cos(g / 4), sp.sin(g / 4)])
assert sp.simplify((H1 * v - E * sp.cos(g / 2) * v).applyfunc(sp.expand_trig)) == sp.zeros(2, 1)
print('F02 review ok')

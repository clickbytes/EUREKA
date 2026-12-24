"""F02 exact checks: light cross term, small-body control, acoustic flux."""
import sympy as sp

th, ph = sp.symbols('theta phi', real=True)
n = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
z = sp.Matrix([0, 0, 1])
ex, ey = sp.symbols('ex ey')           # polarization, transverse to z
exc, eyc = sp.symbols('exc eyc')       # its conjugate
e, ec = sp.Matrix([ex, ey, 0]), sp.Matrix([exc, eyc, 0])
G = sp.Matrix(sp.symbols('G0:3'))
F = G - n * n.dot(G)                   # general transverse amplitude
Fc = sp.Matrix(sp.symbols('H0:3'))
Fc = Fc - n * n.dot(Fc)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# coefficient of the two phases in n.(E_i x B_s* + E_s x B_i*)
first = dot(n, e.cross(n.cross(Fc)))           # phase exp(-ikr(1-u))
second = dot(n, F.cross(z.cross(ec)))          # phase exp(+ikr(1-u))
u = sp.cos(th)
assert sp.simplify(sp.expand(first - dot(e, Fc))) == 0
assert sp.simplify(sp.expand(second - (u * dot(F, ec) - dot(n, ec) * dot(z, F)))) == 0
# Re(first e^-ip + second e^ip) = Re[(conj(first)+second) e^ip]; conj(first)=e*.F
total = dot(ec, F) + second
assert sp.simplify(sp.expand(total.subs(th, 0) - 2 * dot(ec, F).subs(th, 0))) == 0
assert sp.simplify(sp.expand(total.subs(th, sp.pi))) == 0
assert sp.simplify(sp.expand(total.subs(th, sp.pi / 2) - 2 * dot(ec, F).subs(th, sp.pi / 2))) != 0

# small body: scattered = extinction with radiation reaction; more with loss
k, eps, ap, g = sp.symbols('k eps alpha_p g', positive=True)
for extra in (0, g):
    alpha = 1 / (1 / ap - sp.I * (k**3 / (6 * sp.pi * eps) + extra))
    F_d = k**2 / (4 * sp.pi * eps) * (alpha * sp.Matrix([1, 0, 0]) - n * (alpha * n[0]))
    mod2 = sp.simplify(alpha * sp.conjugate(alpha))
    angular = sp.integrate(sp.integrate((1 - n[0]**2) * sp.sin(th), (ph, 0, 2 * sp.pi)), (th, 0, sp.pi))
    s_sc = (k**2 / (4 * sp.pi * eps))**2 * mod2 * angular
    f0 = F_d[0].subs(th, 0)
    s_tot = 4 * sp.pi / k * sp.im(sp.together(f0))
    diff = sp.simplify(s_tot - s_sc)
    if extra == 0:
        assert diff == 0
    else:
        assert sp.simplify(diff - k / eps * mod2 * g) == 0 and diff != 0

# acoustics: (1/2)Re(p v*) equals Im(p* dp/dx)/(2 rho omega)
a, b, c, d, rho, w = sp.symbols('a b c d rho omega', real=True)
p, dp = a + sp.I * b, c + sp.I * d
v = dp / (sp.I * w * rho)
assert sp.simplify(sp.re(sp.expand(p * sp.conjugate(v))) / 2 - sp.im(sp.expand(sp.conjugate(p) * dp)) / (2 * rho * w)) == 0
# control: cross term of two different frequencies averages to zero over the beat period
t = sp.symbols('t')
assert sp.integrate(sp.exp(sp.I * 3 * t), (t, 0, 2 * sp.pi)) == 0
assert sp.integrate(sp.exp(0 * t), (t, 0, 2 * sp.pi)) != 0
print('F02 PASS')

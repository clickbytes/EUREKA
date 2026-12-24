import sympy as sp

x, th, s, mu, om, L, g, t = sp.symbols('x theta s mu omega L g t', positive=True)
n0 = 1 / (sp.exp(x) - 1)

# grey absorption: low and high frequency ask for different temperatures
tau = sp.symbols('tau', positive=True)
low = sp.limit(sp.exp(-tau) * n0.subs(x, om / th) * om, om, 0)
assert sp.simplify(low - th * sp.exp(-tau)) == 0 and low != th

# Kompaneets y distortion
dn = x**-2 * sp.diff(x**4 * sp.diff(n0, x), x)
shift = x * sp.exp(x) / (sp.exp(x) - 1)**2
ratio = dn / shift
target = x * sp.coth(x / 2) - 4
assert sp.simplify((ratio - target).rewrite(sp.exp)) == 0
assert target.subs(x, 1).evalf() != target.subs(x, 5).evalf()
# number: x^2 dn is a total derivative of a function vanishing at both ends
F = x**4 * sp.diff(n0, x)
assert sp.simplify(x**2 * dn - sp.diff(F, x)) == 0
assert sp.limit(F, x, 0) == 0 and sp.limit(F, x, sp.oo) == 0
# energy: x^3 dn = d(x F - x^4 n0) + 4 x^3 n0
assert sp.simplify(x**3 * dn - sp.diff(x * F - x**4 * n0, x) - 4 * x**3 * n0) == 0
assert sp.limit(x * F - x**4 * n0, x, 0) == 0 and sp.limit(x * F - x**4 * n0, x, sp.oo) == 0

# chemical potential: large x fixes theta' = theta, small x then differs
assert sp.limit(1 / (sp.exp(x + mu) - 1), x, 0) == 1 / (sp.exp(mu) - 1)

# mixture of two temperatures: match the first terms of small omega, third fails
w = sp.symbols('w', positive=True)
def ser(T):
    return sp.series(1 / (sp.exp(w / T) - 1), w, 0, 3).removeO()
mix = sp.expand((ser(1) + ser(2)) / 2)
Tfit = mix.coeff(w, -1)
assert Tfit == sp.Rational(3, 2)
assert mix.coeff(w, 1) != sp.expand(ser(Tfit)).coeff(w, 1)

# torsion: divergence of the ray flow in momentum space, on the axis
kx, ky, kz = sp.symbols('kx ky kz')
k0 = sp.sqrt(kx**2 + ky**2 + kz**2)
e = sp.Matrix([0, 1, 0, 0])
l = sp.Matrix([sp.Rational(1, 2), 0, 0, -sp.Rational(1, 2)])
eta = sp.diag(-1, 1, 1, 1)
el, ll = eta * e, eta * l
k = sp.Matrix([k0, kx, ky, kz])
acc = eta.inv() * sp.Matrix([-sum(el[b] * (el[a] * ll[c] - ll[a] * el[c]) * k[b] * k[c]
                                  for b in range(4) for c in range(4)) for a in range(4)])
flow = [acc[i] / k0 for i in (1, 2, 3)]          # dk^i/dt
assert sp.simplify(acc[0] - (sum(k[i] * acc[i] for i in (1, 2, 3))) / k0) == 0   # stays on the cone
divk = sum(sp.diff(flow[i], v) for i, v in enumerate((kx, ky, kz)))
om0 = sp.symbols('om0', positive=True)
assert sp.simplify(divk.subs({kx: 0, ky: 0, kz: om0})) == 1
# the axis ray itself keeps its momentum, so z = 0
assert [sp.simplify(f.subs({kx: 0, ky: 0, kz: om0})) for f in flow] == [0, 0, 0]

# tired light: momentum friction is not Hamiltonian; states shrink by s^-3
div = sum(sp.diff(-g * v, v) for v in (kx, ky, kz))
assert div == -3 * g
assert sp.simplify(sp.exp(sp.integrate(-div, (t, 0, t))) - sp.exp(g * t)**3) == 0
T = sp.symbols('T', positive=True)
planck_int = lambda T_: sp.pi**4 * T_**4 / 15
assert sp.simplify(s**3 * planck_int(T / s) / planck_int(T) - 1 / s) == 0

# mass: exponent squared is not proportional to omega^2
a, m = sp.symbols('a m', positive=True)
q = a**2 * (om**2 - m**2) + m**2
assert sp.simplify(q.subs(om, 2) / q.subs(om, 1) - 4).subs({a: 2, m: sp.Rational(1, 2)}) != 0
assert sp.simplify(q.subs(m, 0) - a**2 * om**2) == 0

# steps lambda(w) = 1+w (lambda0 = w* = 1): n = mean action = g/(e^{g w/theta}-1), g = 1+w
gs = sp.symbols('gs', positive=True)
qs = sp.exp(-gs * x)
assert sp.simplify(gs * qs / (1 - qs) - gs / (sp.exp(gs * x) - 1)) == 0
gn = lambda o, T: (1 + o) / (sp.exp((1 + o) * o / T) - 1)
# transported by s = 2: low frequencies ask for theta' = 1/2, which then fails at omega = 1
assert sp.limit(gn(2 * om, 1) * om, om, 0) == sp.Rational(1, 2) == sp.limit(gn(om, sp.Rational(1, 2)) * om, om, 0)
assert sp.N(gn(2, 1) - gn(1, sp.Rational(1, 2))) != 0

# Kasner: two directions get different factors
p = (sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3))
assert sum(p) == 1 and sum(i**2 for i in p) == 1
assert 8**(-p[0]) != 8**(-p[1])
# exact move of a fraction p of quanta from x to 2x: number kept, not thermal
p, y = sp.symbols('p y', positive=True)
new = (1 - p) * n0 + p * n0.subs(x, x / 2) / 8
assert sp.simplify((x**2 * n0.subs(x, x / 2) / 8).subs(x, 2 * y) * 2 - y**2 * n0.subs(x, y)) == 0
assert sp.simplify(sp.limit(new * x, x, 0) - (1 - sp.Rational(3, 4) * p)) == 0
assert sp.limit((new * sp.exp(x / 2)).subs(p, sp.Rational(1, 4)), x, sp.oo) == sp.Rational(1, 32)

# one state pattern below w*=1, two above: Z=(1-q)^-G gives n = G n0
q = sp.exp(-x)
for G_ in (1, 2):
    assert sp.simplify(-sp.diff(-G_ * sp.log(1 - q), x) - G_ / (sp.exp(x) - 1)) == 0
G = lambda o: 1 if o < 1 else 2
s_ = 2
low, mid = sp.Rational(1, 4), sp.Rational(3, 4)
# low frequencies fix theta' = theta/s; at mid frequencies the factor is then 2
assert sp.Rational(G(s_ * low), G(low)) == 1 and sp.Rational(G(s_ * mid), G(mid)) == 2

# tired light, detector reading the quantum energy: number per volume kept
nu = sp.symbols('nu', positive=True)
nread = s**3 * n0.subs(x, s * nu)
assert sp.simplify(nu**2 * nread - ((s * nu)**2 * n0.subs(x, s * nu)) * s) == 0
assert sp.simplify(sp.limit(nread * nu, nu, 0) - s**2) == 0      # thermal at theta/s would give 1/s
# detector reading the wave frequency: power n*(lambda0/s)*w over lambda0*w modes
grey = n0 / s
assert sp.simplify(sp.limit(grey * x, x, 0) - 1 / s) == 0 and sp.simplify(sp.limit(grey * sp.exp(x), x, sp.oo) - 1 / s) == 0
zz = sp.symbols('zz')
S = zz - t
assert sp.diff(S, t)**2 - sp.diff(S, zz)**2 == 0                 # rays of one phase on the cone

# two cones: low colours follow a = t^(1/2), high colours a = t^(2/3), both cones of a metric
te, k = sp.symbols('te k', positive=True)
factors = []
for power in (sp.Rational(1, 2), sp.Rational(2, 3)):
    ai = te**power
    wi = k / ai                                  # c = 1, comoving k constant
    assert sp.simplify(-wi**2 + k**2 / ai**2) == 0       # on the cone of that metric
    factors.append(sp.simplify(wi.subs(te, 1) / wi.subs(te, 64)))
assert factors == [8, 16]
s1, s2 = factors
# a thermal spectrum must take theta' = 1/8 from low frequencies; the high tail then fails
assert sp.limit(om / (sp.exp(s1 * om) - 1), om, 0) == sp.Rational(1, 8)
assert sp.limit(sp.exp(s2 * om) / (sp.exp(s2 * om) - 1), om, sp.oo) == 1
assert sp.limit(sp.exp(s2 * om) / (sp.exp(s1 * om) - 1), om, sp.oo) == sp.oo

# moving observer: dipole
b = sp.Rational(1, 3)
Tm = lambda m: sp.sqrt(1 - b**2) / (1 - b * m)
assert Tm(1) / Tm(-1) == 2
print('PASS F03')

"""F04: normal density by response, and the value at zero temperature."""
import sympy as sp

p, m, T, c, hb, mu, pF = sp.symbols("p m T c hbar mu p_F", positive=True)
x = sp.symbols("x", positive=True)
# phonons: int_0^oo x^4 e^x/(e^x-1)^2 dx = 4 int x^3/(e^x-1) = 4 Gamma(4) zeta(4)
assert sp.simplify(sp.diff(-1/(sp.exp(x) - 1), x) - sp.exp(x)/(sp.exp(x) - 1)**2) == 0
I = sp.simplify(4*sp.gamma(4)*sp.zeta(4))
assert sp.simplify(I - 4*sp.pi**4/15) == 0
rho_n = sp.Rational(1, 3)/(2*sp.pi**2*hb**3)*T**4/c**5*I
assert sp.simplify(rho_n - 2*sp.pi**2*T**4/(45*hb**3*c**5)) == 0
assert sp.limit(rho_n, T, 0) == 0 and rho_n.subs({T: 1, c: 1, hb: 1}) > 0
# free particles: (1/3) p^2 (-dn/de) integrates by parts to m n
for n in (sp.exp(-p**2/(2*m*T)), sp.exp(-p**4)):
    dn_de = sp.diff(n, p)/(p/m)
    lhs = sp.integrate(sp.simplify(-dn_de*p**4/3), (p, 0, sp.oo))
    rhs = m*sp.integrate(n*p**2, (p, 0, sp.oo))
    assert sp.simplify(lhs - rhs) == 0
# Fermi gas at T=0: rho_n = m n (all of it)
h = 2*sp.pi*hb
rn = sp.Rational(1, 3)*2*4*sp.pi/h**3*pF**4*(m/pF)
n_dens = 2*sp.Rational(4, 3)*sp.pi*pF**3/h**3
assert sp.simplify(rn - m*n_dens) == 0
# fixed background: fraction <= L^2/(N int dx/n); two-piece exact example
a, b = sp.symbols("a b", positive=True)          # density a on half, b on half
frac = 1/(((1/a + 1/b)/2)*((a + b)/2))
assert sp.simplify(1 - frac - (a - b)**2/(a + b)**2) == 0
assert frac.subs({a: 1, b: 3}) == sp.Rational(3, 4) and frac.subs({a: 2, b: 2}) == 1
# minimiser theta' = C/n: any change delta with zero integral raises the energy
C, d = sp.symbols("C delta", real=True)
extra = a*(C/a + d)**2 + b*(C/b - d)**2 - a*(C/a)**2 - b*(C/b)**2
assert sp.expand(extra - (a + b)*d**2) == 0
# Bose bound: x^2 e^x <= (e^x-1)^2, i.e. sinh(x/2) >= x/2
assert sp.simplify(((sp.exp(x) - 1)**2 - sp.exp(x)*4*sp.sinh(x/2)**2).rewrite(sp.exp)) == 0
ser = sp.series(sp.sinh(x/2) - x/2, x, 0, 8).removeO()
assert all(cf > 0 for cf in sp.Poly(ser, x).coeffs())     # sinh(x/2) >= x/2
# eps = p^4: momentum weight o(E) but the Bose integral diverges; eps = c p and p^2 pass the condition
E, d = sp.symbols("E d", positive=True)
assert sp.limit(sp.integrate(p**4, (p, 0, E**sp.Rational(1, 4)))/E, E, 0) == 0
assert sp.limit(sp.integrate(p**4/p**8, (p, d, 1)), d, 0) == sp.oo
for eps in (p, p**2):
    assert sp.integrate(p**4/eps**2, (p, 0, 1)).is_finite
# crystal or any cluster: in the wall frame the minimum moves with the walls
pa, pb, mm, w = sp.symbols("p_a p_b m w", real=True)
lhs = pa**2/(2*mm) - w*pa + pb**2/(2*mm) - w*pb
assert sp.simplify(lhs - ((pa - mm*w)**2 + (pb - mm*w)**2)/(2*mm) + mm*w**2) == 0
# Fermi weight after integration by parts
assert sp.simplify(-sp.diff(sp.exp(x)/(sp.exp(x) + 1)**2, x) - sp.exp(x)*(sp.exp(x) - 1)/(sp.exp(x) + 1)**3) == 0
# crystal in the declared order: ring chain of distinct atoms, centre of mass is a rotor with I = N m R^2.
# Poisson summation: <n> = I W - 4 pi I T exp(-2 pi^2 I T) sin(2 pi I W) + ..., relative slope -> 0
IT = sp.symbols("IT", positive=True)
assert sp.limit(8*sp.pi**2*IT*sp.exp(-2*sp.pi**2*IT), IT, sp.oo) == 0
nn, I_, W_, TT = sp.symbols("n I W T", positive=True)
assert sp.simplify((nn**2/(2*I_) - nn*W_)/TT - (nn - I_*W_)**2/(2*I_*TT) + I_*W_**2/(2*TT)) == 0
# growth is needed: a saturating eps = p^2/(1+p^2) passes the low-energy test but diverges at any T > 0
T_ = sp.symbols("T_", positive=True)
sat = p**2/(1 + p**2)
tail = sp.exp(sat/T_)/(T_*(sp.exp(sat/T_) - 1)**2)
assert sp.limit(tail, p, sp.oo) == sp.exp(1/T_)/(T_*(sp.exp(1/T_) - 1)**2)
assert sp.integrate(p**4/sat**2, (p, 0, 1)).is_finite
# thermal bound: the phase factor adds hbar^2 theta'^2/2m plus a current term that vanishes for real weights
y = sp.symbols("y", real=True)
phi_, th_ = sp.Function("phi")(y), sp.Function("theta")(y)
tw = phi_*sp.exp(sp.I*th_)
dens = sp.expand(sp.diff(tw, y)*sp.diff(phi_*sp.exp(-sp.I*th_), y) - sp.diff(phi_, y)**2)
assert sp.simplify(dens - phi_**2*sp.diff(th_, y)**2) == 0
print("PASS F04")

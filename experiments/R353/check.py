"""R353 exact checks, plus one quadrature for F03."""
import sympy as sp
import mpmath as mp

t = sp.symbols('t', real=True)
a, H, rc, rmax, V = sp.symbols('a H rho_c rho_max V', positive=True)
r = sp.symbols('rho', real=True)

# F01 outside form: max over rho of (rho/3)(1-rho/rho_c) is rho_c/12, so a^2 >= 12/rho_c
f = r/3*(1-r/rc)
top = sp.solve(sp.diff(f, r), r)[0]
assert top == rc/2 and sp.simplify(f.subs(r, top) - rc/12) == 0 and sp.diff(f, r, 2) < 0

# F01 inside form: a = exp(H t), strings with coefficient 3 plus vacuum V
at = sp.exp(H*t)
rho = 3/at**2 + V
p = -rho.coeff(V, 0)/3 - V
assert sp.simplify(sp.diff(rho, t) + 3*H*(rho + p)) == 0
y = sp.simplify(rho - 3/at**2)
assert y == V
H2 = sp.Rational(1, 3)*y*(1 - y/rc)      # y constant: H is constant
assert sp.limit(rho, t, -sp.oo) == sp.oo  # density unbounded: excluded by a density bound
assert sp.integrate(at**3, (t, -sp.oo, 0)) == 1/(3*H)  # finite past 4-volume
# with rho <= rho_max and y >= 0: 3/a^2 <= rho_max
assert sp.solve(sp.Eq(3/a**2, rmax), a) == [sp.sqrt(3)/sp.sqrt(rmax)]

# negative control: outside form, the same matter and a = exp(H t) do NOT solve it
res = H**2 - ((rho/3)*(1 - rho/rc) - 1/at**2)
assert sp.simplify(res.subs({H: sp.sqrt(H2.subs({V: 1, rc: 10})), V: 1, rc: 10, t: -3})) != 0

# F01 slow approach to zero in flat space: finite volume, infinite time (closedness is needed)
assert sp.integrate(sp.exp(3*t), (t, -sp.oo, 0)) == sp.Rational(1, 3)

# F03 periodic average: the running average of one example tends to the cycle average
T = sp.symbols('T', positive=True)
num = sp.integrate(1 + sp.cos(t), (t, 0, T))
assert sp.limit(num/T, T, sp.oo) == 1

# F01 two-sided examples: a = 1/cosh(Ht), y chosen so that y/3 (1 - y/rho_c) = (a'/a)^2
a2 = 1/sp.cosh(H*t)
h = sp.diff(a2, t)/a2
y2 = rc/2*(1 - sp.sqrt(1 - 12*h**2/rc))
assert sp.simplify(y2/3*(1 - y2/rc) - h**2) == 0
# closed, inside form: rho = y + 3/a^2 gives rho/3 - 1/a^2 = y/3; density diverges at both ends
rho2 = y2 + 3/a2**2
assert sp.simplify(rho2/3 - 1/a2**2 - y2/3) == 0
assert sp.limit(rho2.subs({H: 1, rc: 100}), t, sp.oo) == sp.oo
# flat (torus): rho = y2 solves the flat H12 equation and stays bounded
assert sp.limit(y2.subs({H: 1, rc: 100}), t, sp.oo) == 50 - 5*sp.sqrt(88)
# matter law p = -rho - rho'/(3h) stays finite at the turnaround t = 0
assert sp.limit((sp.diff(y2, t)/h).subs({H: 1, rc: 100}), t, 0).is_finite
# finite 4-volume over the whole time line: integral of cosh^-3 is pi/2
u = sp.symbols('u', real=True)
F = (sp.sinh(u)/sp.cosh(u)**2 + sp.atan(sp.sinh(u)))/2
assert sp.simplify((sp.diff(F, u) - 1/sp.cosh(u)**3).rewrite(sp.exp)) == 0
assert sp.limit(F, u, sp.oo) - sp.limit(F, u, -sp.oo) == sp.pi/2
# stiff fluid near a singularity: a = t^(1/3), rho ~ a^-6, a^3 T = 2/t, a log divergence
e = sp.symbols('e', positive=True)
assert sp.limit(sp.integrate(2/sp.Symbol('s', positive=True), (sp.Symbol('s', positive=True), e, 1)), e, 0, '+') == sp.oo

# F03 one closed dust cycle with bounce, curvature outside, Lambda = <T>/4 = -<rho_m>/4
mp.mp.dps = 30
C, RC = mp.mpf(10), mp.mpf(1000)

def adot2(x, L):
    d = C/x**3 + L
    return x*x*d/3*(1 - d/RC) - 1

def G(L):
    lo = mp.findroot(lambda x: adot2(x, L), (mp.mpf('0.2'), mp.mpf('0.6')), solver='anderson')
    hi = mp.findroot(lambda x: adot2(x, L), (mp.mpf('0.7'), mp.mpf(6)), solver='anderson')
    m, h = (lo + hi)/2, (hi - lo)/2
    def dt(th):
        x = m - h*mp.cos(th)
        return x, h*mp.sin(th)/mp.sqrt(abs(adot2(x, L)))
    I0 = mp.quad(lambda th: dt(th)[1], [0, mp.pi/2, mp.pi])
    I3 = mp.quad(lambda th: dt(th)[0]**3*dt(th)[1], [0, mp.pi/2, mp.pi])
    return L + C*I0/I3/4

mp.mp.dps = 20
assert G(mp.mpf(0)) > 0 and G(mp.mpf(-1)) < 0   # sign change: a self-consistent cycle exists
lo, hi = mp.mpf(-1), mp.mpf(0)
for _ in range(30):
    mid = (lo + hi)/2
    lo, hi = (mid, hi) if G(mid) < 0 else (lo, mid)
print('cycle root Lambda =', mp.nstr(lo, 6))
print('PASS R353')

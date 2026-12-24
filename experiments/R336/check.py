"""R336: reconstruction identities, one explicit history, closure sign change. Quadrature, no simulation."""
import sympy as sp
from mpmath import mp, mpf, sqrt, quad, asin, sin, cos, pi
mp.dps = 15

# F01. a(t) -> field. 8 pi G = 1.
t, k, C, R = sp.symbols("t k C R", positive=True)
a = sp.Function("a")(t)
H = a.diff(t)/a
rho = 3*(H**2 + k/a**2)
p = -2*a.diff(t, 2)/a - H**2 - k/a**2
rd, rr = C/a**3, R/a**4
u2 = rho + p - rd - sp.Rational(4, 3)*rr
V = (rho - p - rd - sp.Rational(2, 3)*rr)/2
assert sp.simplify(u2 - (2*(k/a**2 - H.diff(t)) - rd - sp.Rational(4, 3)*rr)) == 0
assert sp.simplify(V - (H.diff(t) + 3*H**2 + 2*k/a**2 - (rd + sp.Rational(2, 3)*rr)/2)) == 0
assert sp.simplify((u2/2 + V).diff(t) + 3*H*u2) == 0            # conservation
assert sp.simplify(a**3*6*(a.diff(t, 2)/a + H**2 + k/a**2)
                   - 6*((a**2*a.diff(t)).diff(t) + a*(k - a.diff(t)**2))) == 0

# F02/F03. rho_phi = rb/(1+y), y = (x/at)^n.
x, at, rb, n = sp.symbols("x at rb n", positive=True)
y = (x/at)**n
rphi = rb/(1 + y)
F2 = -x/3*rphi.diff(x)
assert sp.simplify(F2 - n*rb*y/(3*(1 + y)**2)) == 0
Vx = rphi - F2/2
assert sp.simplify(Vx - rb*(1 + y*(1 - n/6))/(1 + y)**2) == 0
assert sp.simplify(Vx.subs(n, 6) - rb/(1 + (x/at)**6)**2) == 0   # V >= 0
ph = sp.symbols("ph", positive=True)
y_of_phi = sp.sinh(sp.sqrt(sp.Rational(3, 2))*ph)**2
assert sp.simplify(sp.asinh(sp.sqrt(y_of_phi)).rewrite(sp.log) - sp.asinh(sp.sinh(sp.sqrt(sp.Rational(3, 2))*ph)).rewrite(sp.log)) == 0
for val in (0.3, 1.0, 2.0):   # d phi / d ln a = sqrt(6y/(1+y)) solved by y = sinh^2(sqrt(3/2) phi)
    yy = y_of_phi.subs(ph, val)
    dlnadphi = sp.diff(sp.log(y_of_phi)/6, ph).subs(ph, val)
    assert abs(sp.N(dlnadphi*sp.sqrt(6*yy/(1 + yy)) - 1)) < 1e-12
# n = 8 (first try) dips below zero: minimum -rb/48 at y = 7
Y = sp.symbols("Y", positive=True)
g = (1 - Y/3)/(1 + Y)**2
assert sp.solve(g.diff(Y), Y) == [7] and g.subs(Y, 7) == -sp.Rational(1, 48)

# Window today and derivative of f = a'^2 beyond y > 1/2
assert 2*(mpf(2)**-6)/(1 + mpf(2)**-6) < mpf('0.1')
assert sp.simplify((x**2*rphi).diff(x).subs(n, 6) - 2*x*rb*(1 - 2*y.subs(n, 6))/(1 + y.subs(n, 6))**2) == 0

# F02. Closure.
Om, Or = mpf('0.315'), mpf('9.2e-5')
def model(kk, A_t):
    Cn, Rn = 3*Om, 3*Or
    r_b = 3*(1 + kk - Om - Or)*(1 + A_t**-6)
    f = lambda s: Cn/(3*s) + Rn/(3*s*s) + s*s*r_b/(1 + (s/A_t)**6)/3 - kk
    assert abs(f(mpf(1)) - 1) < mpf('1e-12')                   # H0 = 1 today
    return Cn, f
def J(kk, A_t):
    Cn, f = model(kk, A_t)
    lo, hi = Cn/(3*kk), Cn/(2*kk)
    while f(hi) > 0:
        hi *= 2
    for _ in range(55):
        m = (lo + hi)/2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    A = lo
    def h(th):
        s = A*sin(th)**2
        v = f(s) if s > 0 else 0
        return s*(kk - v)/sqrt(v)*2*A*sin(th)*cos(th) if v > 0 else mpf(0)
    cut = [asin(sqrt(z/A)) for z in (mpf(1), A_t/2, A_t, 2*A_t, 5*A_t, A/2) if z < A]
    return 2*quad(h, sorted(set([mpf(0), pi/2] + cut)), maxdegree=5), A
for kk, root, big in ((mpf('0.001'), mpf('10.169229'), 50), (mpf('0.0031'), mpf('6.191132'), 50)):
    j2 = J(kk, mpf(2))[0]
    jb = J(kk, mpf(big))[0]
    jl = J(kk, root*mpf('0.99'))[0]
    jr, A = J(kk, root*mpf('1.01'))
    assert j2 > 0 > jb and jl > 0 > jr
    dust = pi*(3*Om)**2/(18*kk**mpf('1.5'))                    # closed dust cycloid
    assert abs(j2/dust - 1) < mpf('0.02')
    print(f"k={float(kk)} J(2)={float(j2):.0f} J({big})={float(jb):.3g} root a_t~{float(root):.3f} a_max~{float(A):.0f}")

# F05. Necessary size: a_max >= 6.9 for every history of the class with rho_field >= 0 before today.
kk, om = mpf('0.0031'), mpf('0.29')
cost = quad(lambda s: s*(sqrt(om/s - kk) - kk/sqrt(om/s - kk)), [0, 1])
a_min = (3*cost*3*om/(16*kk**mpf('1.5')))**(mpf(1)/3)
assert a_min > mpf('6.9') and 3*om/(8*kk) > 35
v = sp.symbols("v")
assert sp.integrate(k - v**2, (v, -sp.sqrt(k), sp.sqrt(k))) == sp.Rational(4, 3)*k**sp.Rational(3, 2)

# Negative control: a static stage at a = 2 with dust would need negative kinetic energy.
assert 2*mpf('0.0031')/4 - 3*Om/8 < 0
# Review fixes. Sign proof J(2) > 0: constants at the worst corner of the window.
Obm = (1 + mpf('0.0031') - om)*(1 + mpf(2)**-6)
G1 = Obm*(mpf(2)**(mpf(1)/6)*2)**4/3
assert G1/sqrt(om/10 - kk) < 39 and 128*Obm/1000 < mpf('0.1') and om - mpf('0.1') >= mpf('0.19') - mpf('1e-15')
assert mpf('0.345')/10 + 64*Obm/10**4 + mpf('1e-5') <= mpf('0.04') and om/kk >= 93 and mpf('0.19')*83/mpf('0.2') > 78
assert mpf(124)/4225 >= mpf('1.8')/64
# the second form of J: integrands differ by an exact derivative
s_, Om_, Or_, k_ = sp.symbols("s Om Or k", positive=True)
g_ = sp.Function("g")(s_)
f_ = Om_/s_ + Or_/s_**2 + g_ - k_
assert sp.simplify((s_*(k_ - f_) - (Om_ + (s_**2*g_).diff(s_))/2 + (2*s_*f_ + s_**2*f_.diff(s_)/2)).expand()) == 0
# F03: static solution at phi_b needs V'(0) = 0; fitted hilltop
assert sp.diff(rb/sp.cosh(sp.sqrt(sp.Rational(3, 2))*ph)**4, ph, 2).subs(ph, 0) == -6*rb

# F06. Exponent 4: V >= 0, w <= 1/3, G monotone, V'(phi_b) != 0.
assert sp.simplify(Vx.subs(n, 4) - rb*(1 + y.subs(n, 4)/3)/(1 + y.subs(n, 4))**2) == 0
y4 = y.subs(n, 4)
assert sp.simplify((x**4*rb/(1 + y4)/3).diff(x) - 4*rb*x**3/(3*(1 + y4)**2)) == 0
Or_, z4 = sp.Symbol("Or", positive=True), None
u_ = sp.sqrt(F2.subs(n, 4))
phi_lead = sp.integrate(sp.sqrt(sp.Rational(4, 3)*rb)*x**3/(at**2*sp.sqrt(Or_)), (x, 0, x))
V_lead = -sp.Rational(5, 3)*rb*x**4/at**4
assert sp.simplify(V_lead/phi_lead + 10*sp.sqrt(rb*Or_)/(sp.sqrt(3)*at**2)) == 0
# mix of 4 and 6
y6 = y.subs(n, 6)
D = 1 + y4 + y6
F2m = -x/3*(rb/D).diff(x)
assert sp.simplify(F2m - rb*(4*y4 + 6*y6)/(3*D**2)) == 0
assert sp.simplify(rb/D - F2m/2 - rb*(1 + y4/3)/D**2) == 0
def Jmix(kk, A_t):
    r_b = 3*(1 + kk - Om - Or)*(1 + A_t**-4 + A_t**-6)
    f = lambda s: Om/s + Or/s**2 + s*s*r_b/(1 + (s/A_t)**4 + (s/A_t)**6)/3 - kk
    lo, hi = Om/(2*kk), Om/kk
    while f(hi) > 0:
        hi *= 2
    for _ in range(55):
        m = (lo + hi)/2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    A = lo
    def h(th):
        s = A*sin(th)**2
        v = f(s) if s > 0 else 0
        return s*(kk - v)/sqrt(v)*2*A*sin(th)*cos(th) if v > 0 else mpf(0)
    cut = [asin(sqrt(z/A)) for z in (mpf(1), A_t/2, A_t, 2*A_t, 5*A_t, A/2) if z < A]
    return 2*quad(h, sorted(set([mpf(0), pi/2] + cut)), maxdegree=5)
for kk_ in (mpf('0.001'), mpf('0.0031')):
    assert Jmix(kk_, mpf(2)) > 0 > Jmix(kk_, mpf(50))
print(f"cost>={float(cost):.3f} a_max>={float(a_min):.2f}")
print("PASS R336")

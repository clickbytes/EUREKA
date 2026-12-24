#!/usr/bin/env python3
"""R342: exact clock table, least squares (F02), force and energy ceiling (F03)."""
import sympy as sp
R = sp.Rational
A, x, y, f, K, a1, a2, w1, s, eta = sp.symbols('A x y f K a1 a2 w1 s eta')
kCs = R(483, 100)                       # 2 + 2.83
a = y + f*x                             # d ln(m_N/M)
u = sp.expand(a - (x + y))              # d ln(m_p/m_e)
assert u == sp.expand(-(1 - f)*x)

# F01: clock rates in Planck units
opt = (K + 2)*A + x + y
cs = kCs*A + (x + y) - u
moon = 5*a
ring = sp.Integer(0)
assert sp.expand(cs - (a - 2*u + kCs*A)) == 0
assert sp.expand(moon - cs - (4*a + 2*u - kCs*A)) == 0
kap = (3 - w1)*(1 - 2*s) + (3 - (1 - w1))
assert sp.expand(kap.subs(s, 0)) == 5
# pulsar with white dwarf, in atomic-mass units, gives the Nordtvedt form
assert sp.expand((kap - 1)*a - 4*a*(1 - (1 + (1 - w1)/2)*s)) == 0
# neutron star: s_p = -dlnM/dlnG = 3/2 (1-eta) gives dlnM/dlnm = 1 - 2 s_p
assert sp.expand((-2 + 3*eta) - (1 - 2*R(3, 2)*(1 - eta))) == 0

def rank(*clocks):
    return sp.Matrix([[sp.diff(c, v) for v in (A, x, y)] for c in clocks]).rank()
o1, o2 = opt.subs(K, R(-595, 100)), opt.subs(K, R(88, 100))
assert rank(o1 - o2) == 1
assert rank(o1 - o2, o1 - cs) == 2
assert rank(o1 - o2, o1 - cs, moon - cs) == 3
assert rank(o1 - o2, o1 - cs, moon - cs, ring - cs, kap*a - cs) == 3
assert rank(o1 - cs, o2 - cs, o1 - o2) == 2          # no gravity clock: rank 2

# F02: least squares, unit 1e-18 per year
ff = R(93, 1000)
def fit(rows):
    """rows: (coefficients of (A,u,a), value, error)."""
    X = sp.Matrix([r[0] for r in rows]); d = sp.Matrix([r[1] for r in rows])
    W = sp.diag(*[1/R(r[2])**2 for r in rows])
    C = (X.T*W*X).inv()
    p = C*X.T*W*d
    return p, [sp.sqrt(C[i, i]) for i in range(3)]

def data(kq=0, alpha=((R(18, 10), R(25, 10)),), moonv=(-10000, 19200), frac=ff):
    rows = [([1, 0, 0], v, e) for v, e in alpha]
    # E3/Cs = -8.78 A + u - kq x, with x = -u/(1-f); Lange et al.: -31 +- 34
    rows.append(([R(-878, 100), 1 + kq/(1 - frac), 0], -31, 34))
    rows.append(([-kCs, 2 + kq/(1 - frac), 4], moonv[0], moonv[1]))
    return rows

cases = {
    'main (Filzinger, K_q=0)': data(),
    'K_q=0.07': data(kq=R(7, 100)),
    'K_q=-0.016': data(kq=R(-16, 1000)),
    'both alpha values': data(alpha=((R(18, 10), R(25, 10)), (1, R(11, 10)))),
    'f=0.048': data(frac=R(48, 1000)),
    'Gdot and Gddot together': data(moonv=(4000, 26000)),
}
for name, rows in cases.items():
    p, e = fit(rows)
    fr = R(48, 1000) if name == 'f=0.048' else ff
    xv = -p[1]/(1 - fr)
    yv = p[2] - fr*xv
    print('%-26s A=%.2f+-%.2f u=%.1f+-%.0f a=%.0f+-%.0f y=%.0f' % (
        name, p[0], e[0], p[1], e[1], p[2], e[2], yv))
    assert abs(yv - p[2]) < R(1, 100)*e[2]
p, e = fit(data())
assert abs(p[2] + 2490) < 2 and abs(e[2] - 4800) < 2
# published Lange mu (Rb/Cs quark term) instead of E3/Cs gives the same a
assert abs((-10000 - 2*(-8) + kCs*R(18, 10))/4 - p[2]) < 5
# published Ydot/2 recovered: atoms shift a by less than 1 per cent of its error
assert abs(p[2] - (-2500)) < R(1, 100)*e[2]
# negative control: dropping the factor from the atomic clock (n'/n = 5a) changes a by 20 %
wrong = R(-10000, 5)
assert abs(wrong - p[2]) > R(15, 100)*abs(p[2])

# F03
al2 = -((R(21, 10) - 2*R(23, 10))*R(1, 10**5))/2      # alpha^2 at 2 sigma
beta = sp.sqrt(al2/2)
Om = R(3, 10); OL = 1 - Om
H0 = R(70)/R('3.0857e19')*R('3.156e7')                  # per year
moon2 = (R(25, 10) + 2*R(48, 10)/1)*R(1, 10**15)        # |a| at |c|+2 sigma
assert moon2 == R(121, 10)*R(1, 10**15)
own = beta*sp.sqrt(3*OL)*H0                            # times sqrt(1+w)
thr2 = sp.N((2*moon2/own)**2); thr1 = sp.N((moon2/own)**2)
H0t0 = 2/(3*sp.sqrt(OL))*sp.asinh(sp.sqrt(OL/Om))
driven = sp.N(3*Om*H0t0*beta**2*H0)
dm = sp.N(beta*sp.sqrt(6*R(25, 100))*H0)
print('beta<=%.2e own=%.2e*sqrt(1+w) thr2=%.4f thr1=%.4f driven=%.2e dm=%.2e moon=%.2e' % (
    beta, sp.N(own), thr2, thr1, driven, dm, sp.N(moon2)))
assert 0.008 < thr2 < 0.010 and 0.0018 < thr1 < 0.0026
assert moon2/driven > 25
# matter era: phi' = -2 beta H M solves phi'' + 3H phi' = -beta rho/M
t, b = sp.symbols('t b', positive=True)
H = R(2, 3)/t; v = -2*b*H
assert sp.simplify(v.diff(t) + 3*H*v + b*3*H**2) == 0

# F04: straight-line fit to a rate D cos(w t), span T, h = wT/2
h, tt = sp.symbols('h tt', positive=True)
slope = sp.integrate(tt*sp.sin(h*tt)/h, (tt, -1, 1))/sp.integrate(tt**2, (tt, -1, 1))
closed = 3*(sp.sin(h) - h*sp.cos(h))/h**3
assert abs(sp.N((slope - closed).subs(h, R(7, 3)))) < 1e-12
assert abs(sp.N(closed.subs(h, 5*sp.pi))) < 0.02
print('PASS R342')

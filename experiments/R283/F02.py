import sympy as sp

t, x, tau, v, V, D, lam, k, g = sp.symbols('t x tau v V D lam k g', positive=True)

# boundary term of the energy estimate (normal and tangential parts)
Tt, Tn, Tp = sp.symbols('Tt Tn Tp')
flux = D*Tt*Tn - v/2*(tau*Tt**2 + D*(Tn**2 + Tp**2))
target = -v*tau/2*(Tt - v*Tn)**2 - v*D/2*Tp**2
assert sp.simplify((flux - target).subs(D, v**2*tau)) == 0
assert sp.simplify((flux - target).subs(D, 2*v**2*tau)) != 0  # control: wrong cone speed

# Green function: exp(-t/2tau) I0(s/2tau), s^2 = t^2 - x^2/v^2
s = sp.sqrt(t**2 - x**2/v**2)
G = sp.exp(-t/(2*tau))*sp.besseli(0, s/(2*tau))
res = tau*sp.diff(G, t, 2) + sp.diff(G, t) - tau*v**2*sp.diff(G, x, 2)
pt = {t: sp.Rational(7, 3), x: sp.Rational(5, 7), tau: sp.Rational(3, 5), v: sp.Rational(4, 3)}
assert abs(sp.N(res.subs(pt), 40)) < sp.Float('1e-30')
bad = tau*sp.diff(G, t, 2) + sp.diff(G, t) - 2*tau*v**2*sp.diff(G, x, 2)
assert abs(sp.N(bad.subs(pt), 40)) > sp.Float('1e-6')

# boost, c=1: uniform mode in the lab frame
gam = sp.symbols('gam', positive=True)
poly = tau*gam**2*lam**2 + gam*lam - D*gam**2*V**2*lam**2
root = 1/(gam*(D*V**2 - tau))
assert sp.simplify(poly.subs(lam, root)) == 0
vals = {tau: sp.Rational(1, 4), D: 1, V: sp.Rational(3, 4), gam: 1/sp.sqrt(1 - sp.Rational(9, 16))}
assert root.subs(vals) > 0                      # v = 2: grows
assert (1/(vals[gam]*(sp.Rational(1, 8)*vals[V]**2 - vals[tau]))) < 0  # v<1: decays
# order of events for w=3/2, V=4/5
assert 1 - sp.Rational(4, 5)*sp.Rational(3, 2) < 0

# free streaming: sinc is not a damped-wave solution
f = sp.sin(t)/t
r = sp.diff(f, t, 2) + sp.diff(f, t)/tau + v**2*f
# Taylor series at t=0: no constant (tau, v) cancels it
ser = sp.series(r, t, 0, 4).removeO()
assert sp.simplify(ser.coeff(t, 1) + 1/(3*tau)) == 0   # cannot vanish for any finite tau
assert sp.limit(ser.coeff(t, 0), tau, sp.oo) == v**2 - sp.Rational(1, 3)
# without the loss term the t^0 and t^2 terms ask for two different speeds
undamped = sp.series(sp.diff(f, t, 2) + v**2*f, t, 0, 4).removeO()
assert not set(sp.solve(undamped.coeff(t, 0), v)) & set(sp.solve(undamped.coeff(t, 2), v))

# crystal: elimination
P, gq, pe, tR, ex = sp.symbols('P gq pe tR ex')
Pt = -pe*ex - P/tR
assert sp.simplify(tR*gq*Pt + gq*P + tR*gq*pe*ex) == 0

# two-fluid: pressure gradient drops out
rn, rs, s_, T, cm = sp.symbols('rn rs s_ T cm', positive=True)
dT, dp = sp.symbols('dT dp', real=True)
rho = rn + rs
dmu = -s_*dT + dp/rho
an = sp.Symbol('an'); asf = -dmu
sol = sp.solve([rs*asf + rn*an, rn*an + rs*asf + dp], [an, dp], dict=True)[0]
assert sp.simplify(sol[dp]) == 0 and sp.simplify(sol[an] + rs*s_*dT/rn) == 0
u2 = (s_*T/cm)*(rs*s_/rn)
assert sp.simplify(u2 - rs*s_**2*T/(rn*cm)) == 0
# plane with both turning terms: third-order equation, front sqrt(b)
a, b, bp, Om, kx, ky = sp.symbols('a b bp Om kx ky')
eps = sp.Matrix([[0, -1], [1, 0]]); I2 = sp.eye(2); kv = sp.Matrix([kx, ky])
q_e = -sp.I*((lam + a)*I2 + Om*eps).inv()*(b*I2 + bp*eps)*kv
num = sp.expand(sp.numer(sp.together(lam + sp.I*(kv.T*q_e)[0])))
want = sp.expand(lam*((lam + a)**2 + Om**2) + (kx**2 + ky**2)*(b*(lam + a) + Om*bp))
assert sp.expand(num - want) == 0 or sp.expand(num + want) == 0

# several channels keep tau_eff >= D/c^2 (Cauchy-Schwarz, two channels)
D1, D2, t1, t2 = sp.symbols('D1 D2 t1 t2', positive=True)
gap = sp.factor((D1*t1 + D2*t2)*(D1/t1 + D2/t2) - (D1 + D2)**2)
assert sp.simplify(gap - D1*D2*(t1 - t2)**2/(t1*t2)) == 0
# EXA is needed: a causal two-channel body with long-wave tau < D/c^2
half = sp.Rational(1, 200)
chan = [(sp.Integer(1), sp.Integer(1)), (sp.Rational(1, 10), -half)]   # (tau_i, D_i)
c2 = sum(Di/ti for ti, Di in chan)
Dl = sum(Di for ti, Di in chan)
tl = sum(Di*ti for ti, Di in chan)/Dl
assert (c2, Dl, tl) == (sp.Rational(19, 20), sp.Rational(199, 200), sp.Rational(1999, 1990))
assert tl < Dl/c2
cubic = sp.expand(lam*(1 + lam)*(1 + lam/10) + k**2*((1 + lam/10) - half*(1 + lam)))
a3, a2, a1, a0 = sp.Poly(cubic, lam).all_coeffs()
rh = sp.Poly(sp.expand(a2*a1 - a3*a0), k)
assert all(z > 0 for z in rh.coeffs())                                 # stable at every k
# control: with a positive second weight the bound holds
pos = [(sp.Integer(1), sp.Integer(1)), (sp.Rational(1, 10), half)]
assert sum(D_*t_ for t_, D_ in pos)/sum(D_ for t_, D_ in pos) >= sum(D_ for t_, D_ in pos)/sum(D_/t_ for t_, D_ in pos)
print('F02 PASS')

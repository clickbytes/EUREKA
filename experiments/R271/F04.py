"""F04: energy balance, the freedom in the local force, and point-charge failures."""
import sympy as sp

t, tau, m, kap, w = sp.symbols("t tau m kappa omega", positive=True)
v = sp.Matrix([sp.Function(f"v{i}")(t) for i in range(3)])
a = v.diff(t)
j = a.diff(t)
assert sp.simplify(m*tau*a.dot(a) - sp.diff(m*tau*v.dot(a), t) + m*tau*v.dot(j)) == 0
# extra force kappa*v''' does total-derivative work
G = kap*v.diff(t, 3)
assert sp.simplify(G.dot(v) - sp.diff(kap*(v.dot(j) - a.dot(a)/2), t)) == 0
# negative control: kappa*v does work over a period
x = sp.cos(w*t)
work = sp.integrate((kap*sp.diff(x, t))*sp.diff(x, t), (t, 0, 2*sp.pi/w))
assert work != 0
# yet it differs from tau*m*v'' on a periodic motion
assert sp.diff(x, t, 4) != 0
assert sp.integrate(kap*sp.diff(x, t, 4)*sp.diff(x, t), (t, 0, 2*sp.pi/w)) == 0

# covariant extra force d/dtau (da - 3 a^2/(2 c^2) u) is orthogonal to u
s, c, g = sp.symbols("s c g", positive=True)
r = sp.Function("r")(s)          # rapidity, motion on a line
eta = sp.diag(-1, 1)
dot = lambda p, q: sp.simplify((p.T*eta*q)[0])
u = c*sp.Matrix([sp.cosh(r), sp.sinh(r)])
A = u.diff(s)
B = A.diff(s) - sp.Rational(3, 2)*dot(A, A)/c**2*u
assert dot(u, B.diff(s)) == 0
Bbad = A.diff(s) + sp.Rational(3, 2)*dot(A, A)/c**2*u
assert dot(u, Bbad.diff(s)) != 0                        # negative control
# hyperbolic motion: the Lorentz-Dirac reaction vanishes, the extra term does not
hyp = lambda e: sp.simplify(e.subs(r, g*s/c).doit())
ald = A.diff(s) - dot(A, A)/c**2*u
assert hyp(ald) == sp.zeros(2, 1)
assert hyp(dot(A, A)) == g**2
assert hyp(B.diff(s)) != sp.zeros(2, 1)
# Schott four-momentum -m tau a supplies the radiated m tau g^2 u/c^2
schott = -m*tau*A
assert hyp(schott.diff(s) + m*tau*dot(A, A)/c**2*u) == sp.zeros(2, 1)

# stored momentum f(s) u + h(s) a: u.dB/dtau = -c^2 f'(s) sdot - h(s) s
fs, hs = sp.Function("f"), sp.Function("h")
S = dot(A, A)
Bfh = fs(S)*u + hs(S)*A
want = -c**2*sp.diff(fs(S), s) - hs(S)*S
assert sp.simplify((dot(u, Bfh.diff(s)) - want).doit()) == 0
# order of derivatives alone does not fix the force: d(v^2 v)/dt has total-derivative work
G2 = kap*(v.dot(v)*v).diff(t)
assert sp.simplify(G2.dot(v) - sp.diff(kap*sp.Rational(3, 4)*v.dot(v)**2, t)) == 0

# runaway and pre-acceleration
F = sp.symbols("F")
acc = sp.Symbol("a0")*sp.exp(t/tau)
assert sp.simplify(m*(acc - tau*acc.diff(t))) == 0
before, after = F/m*sp.exp(t/tau), F/m
assert sp.simplify(m*(before - tau*before.diff(t))) == 0
assert sp.simplify(m*(after - tau*sp.diff(after, t)) - F) == 0
assert before.subs(t, 0) == after and before.subs(t, -tau) != 0

# bare mass of a shell: m0 = m - 4U/(3c^2) = m (1 - c tau/R)
q, e0, R = sp.symbols("q epsilon0 R", positive=True)
U = q**2/(8*sp.pi*e0*R)
tq = q**2/(6*sp.pi*e0*m*c**3)
assert sp.simplify(m - 4*U/(3*c**2) - m*(1 - c*tq/R)) == 0

# reduction of order: balance holds to first order in tau only
k0, x0 = sp.symbols("k0 x0", positive=True)
X = sp.Function("X")(t)
Fx = -k0*X
accLL = (Fx + tau*sp.diff(Fx, t))/m
# rate of (energy + tau F v) plus radiated power m tau a^2
E = m*X.diff(t)**2/2 + k0*X**2/2
res = E.diff(t) - sp.diff(tau*Fx*X.diff(t), t) + m*tau*accLL**2
res = sp.expand(sp.simplify(res.subs(X.diff(t, 2), accLL)))
assert res != 0                                        # not exact
assert res.coeff(tau, 0) == 0 and res.coeff(tau, 1) == 0 and res.coeff(tau, 2) != 0
print("PASS F04")

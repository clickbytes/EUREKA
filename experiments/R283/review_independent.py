"""Independent exact checks for the review of R283. No author code, no live ledger."""
import sympy as sp

t, s = sp.symbols('t s', real=True)
tau, D, kap, c, T, a, b, Om, g, l, beta, r, rho0 = sp.symbols(
    'tau D kap c T a b Om g l beta r rho0', positive=True)
k, lam = sp.symbols('k lam')

# 1. Telegraph equation from (e, q) with c_v = c and kap = D c
M = sp.Matrix([[0, -sp.I*k/c], [-sp.I*k*kap/tau, -1/tau]])   # (T, q)
disp = sp.expand(tau*M.charpoly(lam).as_expr())
assert sp.simplify(disp.subs(kap, D*c) - (tau*lam**2 + lam + D*k**2)) == 0

# 2. Uniform mode of a moving body (invariant speed 1), built from the derivatives
V, gam = sp.symbols('V gam', positive=True)
dt_rest, dx_rest = gam*lam, gam*V*lam          # d/dx' = 0
P = sp.expand(tau*dt_rest**2 + dt_rest - D*dx_rest**2)
roots = sp.solve(P, lam)
grow = 1/(gam*(D*V**2 - tau))
assert any(sp.simplify(x - grow) == 0 for x in roots)
# tau >= D: no root grows for V<1 ; tau < D: growth for V close to 1
assert grow.subs({D: 1, tau: 1, V: sp.Rational(9, 10), gam: 1}) < 0
assert grow.subs({D: 1, tau: sp.Rational(1, 2), V: sp.Rational(9, 10), gam: 1}) > 0

# 3. Entropy: the box with s(e) falls; with s* it does not
r1, r2 = [(-1 + sg*sp.sqrt(1 - 4*tau*D*k**2))/(2*tau) for sg in (1, -1)]
f = sp.Function('f')(t)
fdd = -(f.diff(t) + D*k**2*f)/tau
S_se = -c*f**2/(2*T**2)                                # per cos^2 average, dropped
q = -c*f.diff(t)/k                                     # amplitude of q sin kx
S_star = S_se - tau*q**2/(2*D*c*T**2)
rate = sp.simplify(S_star.diff(t).subs(f.diff(t, 2), fdd))
assert sp.simplify(rate - q**2/(D*c*T**2)) == 0
# s(e) alone, start f=0, f'=1: S'=0 and S''=-c/T^2 < 0
d2 = S_se.diff(t, 2).subs(f.diff(t), 1).subs(f, 0).doit()
assert sp.simplify(d2 + c/T**2) == 0

# 4. Plane with a turning term: temperature equation is third order, front sqrt(b)
kx, ky = sp.symbols('kx ky', real=True)
eps = sp.Matrix([[0, -1], [1, 0]])
kv = sp.Matrix([kx, ky])
A = lam + a
q_e = -sp.I*b*(A*sp.eye(2) + Om*eps).inv()*kv           # q per unit e
poly = sp.together(lam + sp.I*(kv.T*q_e)[0])
num = sp.expand(sp.numer(poly))
want = sp.expand(lam*(A**2 + Om**2) + b*(kx**2 + ky**2)*A)
assert sp.simplify(num - want) == 0 or sp.simplify(num + want) == 0
z, mu = sp.symbols('z mu')
lead = sp.limit(sp.expand(want.subs({lam: mu*z, kx: z, ky: 0}))/z**3, z, sp.oo)
assert sp.expand(lead - mu*(mu**2 + b)) == 0            # speeds 0 and +-sqrt(b)

# 5. Turning term in space plus second gradients: decays at every k if l > c_t tau/2
ct = sp.symbols('ct', positive=True)
for sg in (1, -1):
    rate_num = 1 + sg*ct*tau*k + l**2*k**2              # tau*lam = -rate_num
    square = (l*k + sg*ct*tau/(2*l))**2 + 1 - (ct*tau/(2*l))**2
    assert sp.expand(rate_num - square) == 0
assert 1 - (sp.Rational(1, 1)/(2*1))**2 > 0             # ct tau = 1, l = 1
assert (1 - 1*3) < 0                                    # control: l=0, k=3 grows

# 6. One dimension, broken reflection: tau q' + q = -kap T_x + g e
x, y = sp.symbols('x y', real=True)
p = sp.expand(tau*(sp.I*y)**2 + sp.I*y + D*x**2 + sp.I*g*x)
sol_y = sp.solve(sp.im(p), y)[0]
assert sp.expand(sp.re(p).subs(y, sol_y) - x**2*(D - tau*g**2)) == 0   # stable iff g^2 < D/tau
h = sp.symbols('h')
pn = h**2 + h + 1 + sp.I*sp.Rational(1, 2)              # tau=D=k=1, g=1/2
assert all(sp.re(sp.N(z0)) < 0 for z0 in sp.solve(pn, h))

# 7. Fading memory of the DENSITY gives a first-order (bulk viscosity) term
rho = lambda u: rho0 + r*u
mean = sp.integrate(sp.exp(-s/tau)/tau*rho(t - s), (s, 0, sp.oo))
excess = sp.simplify(beta*(rho(t) - mean))              # F[history] - f(present value)
assert sp.simplify(excess - beta*tau*r) == 0            # r = -rho div u: zeta = beta*tau*rho

# 8. With an integrable weight w, a law f(Y(t)) is not "fading memory"
hh = sp.symbols('hh', positive=True)
overlap = sp.integrate(sp.exp(-s)*(1 - s/hh), (s, 0, hh))   # bump of height 1 at the present
assert sp.limit(overlap, hh, 0) == 0                        # bound -> 0 while |delta f| = 1

# 9. A fast momentum loss does not remove oscillating wavenumbers of the same equation
v, tR = sp.symbols('v tR', positive=True)
k_big = 1/(v*tR)
assert sp.simplify(2*v*k_big*tR) == 2

# ---- Second round ----

# 10. The law at all scales (EXA) is needed for tau >= D/c^2: a fast channel of negative weight
al, be, A, am = sp.Integer(1), sp.Integer(10), sp.Integer(1), sp.Rational(1, 20)
K = lambda z0: A/(z0 + al) - am/(z0 + be)           # q = -K(d/dt) dT/dx, c_v = 1
z0 = sp.symbols('z0')
kap_eff = K(0)
tau_eff = -sp.diff(K(z0), z0).subs(z0, 0)/kap_eff
# (T, q1, q2): characteristic speeds 0 and +-sqrt(A-am): real, distinct, hence causal
h = sp.symbols('h')
C = sp.Matrix([[0, 1, 1], [A, 0, 0], [-am, 0, 0]])
assert sp.expand(C.charpoly(h).as_expr() - h*(h**2 - (A - am))) == 0 and A - am > 0
c2 = A - am                                         # take c equal to the front speed
assert tau_eff == sp.Rational(1999, 1990) and tau_eff < kap_eff/c2
assert al < A/c2 and tau_eff > 0 and kap_eff > 0    # also tau_1 < D_1/c^2
# every mode decays at every k (Routh, K2 = k^2 > 0)
K2 = sp.symbols('K2', positive=True)
cub = sp.Poly(sp.numer(sp.together(z0 + K2*K(z0))), z0)
a3, a2, a1, a0 = cub.all_coeffs()
assert a3 > 0 and a2 > 0 and all(cf > 0 for cf in sp.Poly(a0, K2).coeffs())
assert all(cf > 0 for cf in sp.Poly(sp.expand(a2*a1 - a3*a0), K2).coeffs())
# passive too: Re K(i w) >= 0
w = sp.symbols('w', real=True)
num = sp.expand(A*al*(be**2 + w**2) - am*be*(al**2 + w**2))
assert all(cf > 0 for cf in sp.Poly(num, w).coeffs())
# control: with positive weights the Cauchy-Schwarz bound holds
kp = lambda z0: A/(z0 + al) + am/(z0 + be)
assert -sp.diff(kp(z0), z0).subs(z0, 0)/kp(0) > kp(0)/(A + am)

# 11. F04 without "no couple stress": a rotation term is isotropic, mirror symmetric, first order
ux, uy, vx, vy = sp.symbols('ux uy vx vy')          # G_ij = d_j u_i
G = sp.Matrix([[ux, uy], [vx, vy]])
P = lambda H: (H - H.T)/2
for R in (sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)], [sp.Rational(4, 5), sp.Rational(3, 5)]]),
          sp.diag(1, -1)):
    assert sp.expand(P(R*G*R.T) - R*P(G)*R.T) == sp.zeros(2, 2)
assert P(G) != sp.zeros(2, 2)

# 12. The first-moment countermodel breaks "slopes of order eps^2": the slope is eps^2 ln(1/eps)
e = sp.symbols('e', positive=True)
I = sp.log(1 + 1/e) + 1/(1 + 1/e) - 1               # lower bound of |term|/e
assert sp.limit((e*(e*I))/e**2, e, 0, '+') == sp.oo   # not O(e^2)
assert sp.limit((e*(e*I))/e, e, 0, '+') == 0           # but o(e)

print('R283 review PASS')

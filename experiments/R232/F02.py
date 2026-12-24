"""R232/F02 exact checks: Noether identities, quasi-invariance, delay model."""
import sympy as sp

t, tau = sp.symbols('t tau', real=True)
m, b, g, kap = sp.symbols('m b g kappa', positive=True)
X, Y = sp.Function('x')(t), sp.Function('y')(t)

# Second-order identity dH/dt = -E*qdot for L = generic cubic in (q,qd,qdd) plus a mixed function.
q0, q1, q2 = sp.symbols('q0 q1 q2')
mons = [q0**i*q1**j*q2**l for i in range(4) for j in range(4 - i) for l in range(4 - i - j)]
L = sum(c*mn for c, mn in zip(sp.symbols(f'k0:{len(mons)}'), mons)) + sp.exp(q0*q2)*sp.cos(q1)
sub = {q0: X, q1: X.diff(t), q2: X.diff(t, 2)}
L0, L1, L2 = (sp.diff(L, s).subs(sub) for s in (q0, q1, q2))
Lt = L.subs(sub)
E = L0 - L1.diff(t) + L2.diff(t, 2)
P0, P1 = L1 - L2.diff(t), L2
H = P0*X.diff(t) + P1*X.diff(t, 2) - Lt
assert sp.expand((H.diff(t) + E*X.diff(t)).doit()) == 0
assert sp.expand((P0.diff(t) - (L0 - E)).doit()) == 0
# Negative control: dropping the second-order momentum breaks the identity.
assert sp.expand((((L1*X.diff(t) + P1*X.diff(t, 2) - Lt).diff(t)) + E*X.diff(t)).doit()) != 0

def el(L, q):
    return (sp.diff(L, q.diff(t)).diff(t) - sp.diff(L, q)).doit()

# Planar magnetic field: canonical momentum minus Lambda is conserved, mv is not.
L = m*(X.diff(t)**2 + Y.diff(t)**2)/2 + b*(X*Y.diff(t) - Y*X.diff(t))/2
on = sp.solve([el(L, X), el(L, Y)], [X.diff(t, 2), Y.diff(t, 2)], dict=True)[0]
for Q in (m*X.diff(t) - b*Y, m*Y.diff(t) + b*X, m*(X.diff(t)**2 + Y.diff(t)**2)/2):
    assert sp.simplify(Q.diff(t).subs(on)) == 0
assert sp.simplify((m*X.diff(t)).diff(t).subs(on)) != 0

# Delay model: exact solution, mechanical momentum varies, history charge is constant.
w = sp.sqrt(2*kap/m)
x1 = lambda s: sp.cos(w*s)
x2 = lambda s: -sp.cos(w*(s + tau))
assert sp.simplify(m*sp.diff(x1(t), t, 2) + kap*(x1(t) - x2(t - tau))) == 0
assert sp.simplify(m*sp.diff(x2(t), t, 2) - kap*(x1(t + tau) - x2(t))) == 0
Pm = m*(sp.diff(x1(t), t) + sp.diff(x2(t), t))
assert Pm.diff(t).subs({t: 0, m: 2, kap: 1, tau: sp.pi/2}) != 0
s = sp.symbols('s')
f = sp.simplify(x1(s) - x2(s - tau))
assert f == 2*sp.cos(w*s)
I = 2*(sp.sin(w*(t + tau)) - sp.sin(w*t))/w
assert sp.simplify(I.diff(t) - (f.subs(s, t + tau) - f.subs(s, t))) == 0
assert sp.simplify((Pm - kap*I).diff(t)) == 0

# Lorentz bracket [d_t, t d_x + K x d_t] = d_x.
x, tt, K = sp.symbols('x tt K')
F = sp.Function('F')(tt, x)
Boost = lambda h: tt*h.diff(x) + K*x*h.diff(tt)
assert sp.simplify(Boost(F).diff(tt) - Boost(F.diff(tt)) - F.diff(x)) == 0

# Delay with a general potential: energy carries a history term.
a, bb, Wp = sp.Function('a'), sp.Function('b'), sp.Function('Wp')
f_ = lambda u_: a(u_) - bb(u_ - tau)
dKE = -Wp(f_(t))*a(t).diff(t) + Wp(f_(t + tau))*bb(t).diff(t)
dW = Wp(f_(t))*(a(t).diff(t) - bb(t - tau).diff(t))
dI = Wp(f_(t + tau))*bb(t).diff(t) - Wp(f_(t))*bb(t - tau).diff(t)
assert sp.simplify((dKE + dW - dI).doit()) == 0

# Constant two-forms in spacetime invariant under all boosts (step 5).
def invariant_dim(d, K):
    n = d + 1
    F, syms, eqs = sp.zeros(n), [], []
    for i in range(n):
        for j in range(i + 1, n):
            c = sp.Symbol(f'F{i}{j}')
            F[i, j], F[j, i] = c, -c
            syms.append(c)
    for i in range(1, n):
        M = sp.zeros(n)                 # delta t = K x_i, delta x_i = t
        M[0, i], M[i, 0] = K, 1
        eqs += list(M.T*F + F*M)
    A = sp.Matrix([[sp.diff(e_, c) for c in syms] for e_ in eqs])
    return len(syms) - A.rank()

assert invariant_dim(2, 1) == 0 and invariant_dim(3, 1) == 0
assert invariant_dim(1, 1) == 1 and invariant_dim(3, 0) > 0      # exceptions
print('PASS R232 F02')

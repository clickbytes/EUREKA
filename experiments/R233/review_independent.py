"""R233 independent reviewer checks. Exact symbolic/rational arithmetic only."""
import itertools
import sympy as sp

t = sp.symbols('t')

# ---------------- F02: no multiplier, any dependence ----------------
x, y, vx, vy = sp.symbols('x y vx vy')
X, V = [x, y], [vx, vy]
f = sp.Matrix([-vy, -y])
g11, g12, g22 = [sp.Function(n)(t, x, y, vx, vy) for n in ('g11', 'g12', 'g22')]
g = sp.Matrix([[g11, g12], [g12, g22]])
Gam = lambda e: (e.diff(t) + sum(V[k]*e.diff(X[k]) + f[k]*e.diff(V[k]) for k in range(2)))
N = sp.Matrix(2, 2, lambda i, j: -f[i].diff(V[j])/2)
Phi = sp.Matrix(2, 2, lambda i, j: -f[i].diff(X[j])) - N*N - N.applyfunc(Gam)
assert Phi == sp.diag(0, 1)
a = g*Phi - (g*Phi).T
assert a[0, 1] == g12                       # forces g12 = 0
H = (g.applyfunc(Gam) - g*N - N.T*g).subs(g12, 0).doit()
assert sp.simplify(H[0, 1] + g11/2) == 0    # then g11 = 0, so det g = 0

# degenerate first-order L: rank-one EL expressions have strictly more solutions
# (one scalar equation c.(a-f)=0 for two accelerations); rank zero has no law.
ax, ay = sp.symbols('ax ay')
c1, c2 = sp.symbols('c1 c2', nonzero=True)
law = sp.Matrix([ax, ay]) - f
one = c1*law[0] + c2*law[1]
extra = {ax: f[0] + c2, ay: f[1] - c1}
assert one.subs(extra) == 0 and law.subs(extra) != sp.zeros(2, 1)

# second-order Lagrangian equivalent only through a differential operator
xf, yf = sp.Function('x')(t), sp.Function('y')(t)
Xf = xf - yf.diff(t)
L3 = Xf.diff(t)**2/2 + yf.diff(t)**2/2 - yf**2/2


def EL(L, q, order=3):
    out = 0
    for k in range(order + 1):
        d = q.diff(t, k) if k else q
        s = sp.Dummy()
        part = L.subs(d, s).diff(s).subs(s, d)
        out += (-1)**k*(part.diff(t, k) if k else part)
    return sp.expand(out.doit())


Ex, Ey = EL(L3, xf), EL(L3, yf)
law_x, law_y = xf.diff(t, 2) + yf.diff(t), yf.diff(t, 2) + yf
assert sp.expand(Ex + law_x - law_y.diff(t)) == 0
assert sp.expand(Ey + law_y - Ex.diff(t)) == 0
# hence the operator (law_x, law_y) -> (Ex, Ey) has a differential inverse
assert sp.expand(law_y - (-Ey + Ex.diff(t))) == 0
assert sp.expand(law_x - (-Ex + law_y.diff(t))) == 0

# ---------------- F04: volume kept, spectrum not paired ----------------
A = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-2, 0, 3, 0], [0, -5, 0, -3]])
lam = sp.symbols('lam')
p = A.charpoly(lam).as_expr()
assert A.trace() == 0 and sp.expand(p - p.subs(lam, -lam)) != 0

# ---------------- F05, FR01 in one dimension (rapidity th, K = 1) ----------------
th, al, be, C, E0, p0 = sp.symbols('th alpha beta C E0 p0')
# premises: -p' = beta E + d, -E' = alpha p, E' = tanh(th) p'
# so p'' = -beta E' = -beta tanh p', p' = C cosh^-beta
dp = C*sp.cosh(th)**(-be)
assert sp.simplify((dp.diff(th)/dp + be*sp.tanh(th)).rewrite(sp.exp)) == 0
res = sp.simplify(((sp.tanh(th)*dp).diff(th) + al*dp)/dp)
r0 = res.subs(th, 0)
rinf = sp.limit(res, th, sp.oo)
sol = sp.solve([r0, rinf], [al, be], dict=True)
assert sol == [{al: -1, be: -1}]
assert sp.simplify(res.subs(sol[0])) == 0
E, P = C*sp.cosh(th) + E0, C*sp.sinh(th) + p0
assert sp.simplify(E.diff(th) - sp.tanh(th)*P.diff(th)) == 0

# ---------------- FR09: multipliers for the linear tensor operator ----------------
eta = sp.diag(-1, 1, 1, 1)
kk = sp.symbols('k0:4')
kup = eta*sp.Matrix(kk)
k2 = sum(kk[i]*kup[i] for i in range(4))
pairs = list(itertools.combinations_with_replacement(range(4), 2))


def basis(q):
    h = sp.zeros(4)
    h[q[0], q[1]] = h[q[1], q[0]] = 1
    return h


def op(h, a_, b_):
    tr = sum(eta[i, i]*h[i, i] for i in range(4))
    kh = [sum(kup[r]*h[r, n] for r in range(4)) for n in range(4)]
    kkh = sum(kup[i]*kh[i] for i in range(4))
    return sp.Matrix(4, 4, lambda i, j: a_*(k2*h[i, j] - kk[i]*kh[j] - kk[j]*kh[i])
                     + b_*kk[i]*kk[j]*tr - b_*eta[i, j]*k2*tr + a_*eta[i, j]*kkh)


Gm = sp.Matrix(10, 10, lambda i, j: sum((eta*basis(pairs[i])*eta)[r, s]*basis(pairs[j])[r, s]
                                        for r in range(4) for s in range(4)))


def opmat(a_, b_):
    out = [op(basis(q), a_, b_) for q in pairs]
    return sp.Matrix(10, 10, lambda i, j: out[j][pairs[i]])


def trace_mult(l):
    cols = []
    for q in pairs:
        h = basis(q)
        tr = sum(eta[i, i]*h[i, i] for i in range(4))
        m = h + l*eta*tr
        cols.append([m[r] for r in pairs])
    return sp.Matrix(cols).T


def selfadj(O):
    return (Gm*O - (Gm*O).T).applyfunc(sp.expand) == sp.zeros(10)


a_, b_ = sp.symbols('a b')
l = (b_ - a_)/(2*a_)
O = opmat(a_, b_)
M = trace_mult(l)
assert selfadj((M*O).applyfunc(sp.cancel))
assert not selfadj(O)
assert sp.factor(M.det()) == sp.factor(1 + 4*l)          # = (2b - a)/a


def multiplier_space(O_):
    """All constant 10x10 M (no Lorentz covariance assumed) with M O self-adjoint."""
    mons = [u*v for u, v in itertools.combinations_with_replacement(kk, 2)]
    polys = [[sp.Poly(O_[i, j], *kk) for j in range(10)] for i in range(10)]
    coef = [sp.Matrix(10, 10, lambda i, j: polys[i][j].coeff_monomial(m)) for m in mons]
    rows = []
    for Q in coef:
        for i in range(10):
            for j in range(i + 1, 10):
                row = {}
                for r in range(10):
                    # (Gm M Q)[i,j] - (Gm M Q)[j,i]
                    for s in range(10):
                        val = Gm[i, r]*Q[s, j] - Gm[j, r]*Q[s, i]
                        if val:
                            row[10*r + s] = row.get(10*r + s, 0) + val
                if row:
                    rows.append(row)
    from sympy.polys.matrices import DomainMatrix
    from sympy import QQ
    sdm = {n: {k: QQ(int(sp.numer(v)), int(sp.denom(v))) for k, v in row.items()}
           for n, row in enumerate(rows)}
    dm = DomainMatrix(sdm, (len(rows), 100), QQ)
    ns = dm.to_sparse().nullspace().to_Matrix()
    return [sp.Matrix(10, 10, list(ns.row(n))) for n in range(ns.rows)]


regular = multiplier_space(opmat(2, 3))          # beta != alpha/2 : a multiple of M only
assert len(regular) == 1 and regular[0].rank() == 10
singular = multiplier_space(opmat(2, 1))         # beta = alpha/2
assert all(m.rank() < 10 for m in singular) and len(singular) <= 1
print('multiplier space dimensions:', len(regular), len(singular),
      'ranks:', [m.rank() for m in singular])

# gauge invariance still selects beta = alpha, with or without the multiplier
xi = sp.symbols('xi0:4')
h = sp.Matrix(4, 4, lambda i, j: kk[i]*xi[j] + kk[j]*xi[i])
assert op(h, a_, a_).applyfunc(sp.expand) == sp.zeros(4)
assert op(h, a_, b_).applyfunc(sp.expand) != sp.zeros(4)
# the effective source of the action is not conserved
T00 = sp.symbols('T0:4')
T = sp.Matrix(4, 4, lambda i, j: T00[min(i, j)] if 0 in (i, j) else 0)
trT = sum(eta[i, i]*T[i, i] for i in range(4))
ls = sp.symbols('lambda')
extra = [sum(kup[m]*(ls*eta*trT)[m, n] for m in range(4)) for n in range(4)]
assert extra == [ls*trT*kk[n] for n in range(4)]

# ---------------- second round, 2026-12-24 ----------------
# one mode: Omega = F(r) dr^dtheta, d_t phi = -omega d_theta, d_j phi = +k d_theta
r_, om_, kv_, d_r, d_th = sp.symbols('r omega k dr dtheta')
F_ = sp.Function('F')(r_)
Om = lambda u1, u2: F_*(u1[0]*u2[1] - u1[1]*u2[0])
assert sp.expand(-Om((d_r, d_th), (0, -om_)) - om_*F_*d_r) == 0     # dE = omega dJ
assert sp.expand(Om((d_r, d_th), (0, kv_)) - kv_*F_*d_r) == 0       # dP = k dJ

# |phi|^4: symplectic area of the plane-wave family equals the Noether J
a0, V0, w_, chi = sp.symbols('a V w chi', positive=True)
w_r = sp.Function('w')(r_)
ph_ = r_*sp.exp(sp.I*chi)
dot = -sp.I*w_r*ph_
one_form_chi = a0*V0*(sp.conjugate(dot.subs(r_, sp.Symbol('s', positive=True)))
                      * ph_.subs(r_, sp.Symbol('s', positive=True)).diff(chi))
one_form_chi = one_form_chi + sp.conjugate(one_form_chi)
s_ = sp.Symbol('s', positive=True)
area = sp.simplify(one_form_chi.subs({sp.conjugate(sp.Function('w')(s_)): sp.Function('w')(s_),
                                      sp.conjugate(chi): chi}))
assert sp.simplify(area.subs(sp.conjugate(sp.exp(sp.I*chi)), sp.exp(-sp.I*chi))
                   + 2*a0*V0*sp.Function('w')(s_)*s_**2) == 0        # |loop|/2pi = 2aVw r^2

# damping: a damped/antidamped pair has a nondegenerate invariant form at rest
g_, w0 = sp.symbols('gamma omega0', positive=True)
q_, Q_, dq, dQ = sp.symbols('q Q dq dQ')
state = [q_, Q_, dq, dQ]
rhs = [dq, dQ, -g_*dq - w0**2*q_, g_*dQ - w0**2*Q_]
Ab = sp.Matrix(4, 4, lambda i, j: rhs[i].diff(state[j]))
mom = [dQ - g_*Q_/2, dq + g_*q_/2]                # from L = dq dQ + g/2 (q dQ - dq Q) - w0^2 q Q
J4_ = sp.Matrix([mom, [q_, Q_]]).reshape(4, 1)
Tm = J4_.jacobian(state)
Js = sp.Matrix([[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]])
Om0 = Tm.T*Js*Tm
assert (Ab.T*Om0 + Om0*Ab).applyfunc(sp.expand) == sp.zeros(4) and Om0.det() != 0

# velocity-dependent variables (same number, none added) give an algebraic multiplier
X_ = xf - yf.diff(t)
LX = X_.diff(t)**2/2 + yf.diff(t)**2/2 - yf**2/2
Xn = sp.Function('X')(t)
LXn = Xn.diff(t)**2/2 + yf.diff(t)**2/2 - yf**2/2
assert sp.expand(EL(LXn, Xn) - (-Xn.diff(t, 2))) == 0
assert sp.expand(EL(LXn, yf) + law_y) == 0

print('PASS R233 independent review')

"""R232 independent review: exact witnesses behind the findings in review.md."""
import sympy as sp

# 1. The mixing term kappa v1 v2 keeps additive E and p with masses m_a + kappa.
v1, v2, m1, m2, k = sp.symbols('v1 v2 m1 m2 kappa')
M1, M2 = m1 + k, m2 + k
T = m1*v1**2/2 + m2*v2**2/2 + k*v1*v2
P = sp.diff(T, v1) + sp.diff(T, v2)
assert sp.expand(P - (M1*v1 + M2*v2)) == 0
# T minus the additive energy depends on the relative speed only, hence so does T - P^2/2M.
add = M1*v1**2/2 + M2*v2**2/2
assert sp.expand(T - add + k*(v1 - v2)**2/2) == 0
u = v1 - v2
assert sp.simplify(T - P**2/(2*(M1 + M2)) - (M1*M2/(M1 + M2) - k)*u**2/2) == 0
assert sp.simplify(add - P**2/(2*(M1 + M2)) - M1*M2/(M1 + M2)*u**2/2) == 0

# 2. Repair: three bodies, mixing on the pair (1,2), body 3 hits body 1.
ka = 1
W = sp.Matrix([[2, ka, 0], [ka, 3, 0], [0, 0, 5]])     # p = W v
e = sp.Matrix([1, 0, -1])
v = sp.Matrix([1, sp.Rational(1, 3), 0])
J = -2*(e.T*v)[0]/(e.T*W.inv()*e)[0]
w = v + J*W.inv()*e
masses = [sum(W.row(i)) for i in range(3)]
E = lambda x: (x.T*W*x)[0]/2
assert J != 0 and E(w) == E(v)
assert sum(W*w) == sum(W*v)
assert sum(M*x**2 for M, x in zip(masses, w)) != sum(M*x**2 for M, x in zip(masses, v))

# 3. Law N in one dimension has position-dependent momenta.
#    g = -(1/2) int_0^{T/2} r(flow_s) ds obeys dg/dt = r if r(t+T/2) = -r(t).
t, s, c = sp.symbols('t s c')
r = lambda z: sp.cos(z) + c*sp.cos(3*z)          # half-period antisymmetric test signal
g = -sp.integrate(r(t + s), (s, 0, sp.pi))/2
assert sp.simplify(g.diff(t) - r(t)) == 0
# Negative control: a signal without the antisymmetry fails.
r_bad = lambda z: sp.cos(2*z)
g_bad = -sp.integrate(r_bad(t + s), (s, 0, sp.pi))/2
assert sp.simplify(g_bad.diff(t) - r_bad(t)) != 0
# Relative energy of law N.
x = sp.Function('x')(t)
kk, lam = sp.symbols('k lam', positive=True)
Er = x.diff(t)**2/2 + kk*x**2/2 + lam*x**4/4
assert sp.expand(Er.diff(t).subs(x.diff(t, 2), -kk*x - lam*x**3)) == 0

# 4. Delay model with a general potential: energy also has a history term.
tau = sp.symbols('tau')
a, b = sp.Function('a'), sp.Function('b')
Wp = sp.Function('Wp')                             # W'
f = lambda z: a(z) - b(z - tau)
dKE = -Wp(f(t))*a(t).diff(t) + Wp(f(t + tau))*b(t).diff(t)
dWt = Wp(f(t))*(a(t).diff(t) - b(t - tau).diff(t))
h = Wp(f(t))*b(t - tau).diff(t)                    # integrand of I
dI = Wp(f(t + tau))*b(t).diff(t) - h               # d/dt of int_t^{t+tau}
assert sp.simplify((dKE + dWt - dI).doit()) == 0

# 5. Constant field strength invariant under all boosts (R220/F05 R1).
def invariant_dim(d, K):
    n = d + 1
    F = sp.zeros(n)
    syms = []
    for i in range(n):
        for j in range(i + 1, n):
            q = sp.Symbol(f'F{i}{j}')
            F[i, j], F[j, i] = q, -q
            syms.append(q)
    eqs = []
    for i in range(1, n):
        X = sp.zeros(n)                            # delta t = K x_i, delta x_i = t
        X[0, i], X[i, 0] = K, 1
        eqs += list(X.T*F + F*X)
    A = sp.Matrix([[sp.diff(q, z) for z in syms] for q in eqs])
    return len(syms) - A.rank()

assert invariant_dim(1, 1) == 1                    # uniform field survives in 1+1
assert invariant_dim(2, 1) == 0 and invariant_dim(3, 1) == 0
assert invariant_dim(2, 0) > 0                     # Galilean uniform field survives

# 6. Event term Phi(T,X): boost plus one translation gives the other (K>0).
T_, X_, K = sp.symbols('T X K', positive=True)
Phi = sp.Function('Phi')(T_, X_)
B = lambda h_: T_*h_.diff(X_) + K*X_*h_.diff(T_)
assert sp.simplify(B(Phi).diff(T_) - B(Phi.diff(T_)) - Phi.diff(X_)) == 0
assert sp.simplify(B(Phi).diff(X_) - B(Phi.diff(X_)) - K*Phi.diff(T_)) == 0
g_, h_ = sp.symbols('g h')
assert B(g_*X_) != 0 and B(-h_*T_) != 0            # both F05 event terms break boosts
assert (-h_*T_).diff(X_) == 0                      # Galilean boost T dX keeps -hT

# 7. Ledger: strictness and separation listed on their own.
union = set('REL ISO HOM UNQ GLO FIN FST CLS CON STR ONE PER PRE CEN ACT PHA LIN QNT CNT SPC LNK MET RAT NOF'.split())
assert len(union) == 24
assert len((union - {'CON'}) | {'SEP', 'STRICT_INT'}) == 25
# 8. Second round: boost condition on an offset event term.
dB, cn, c0_, gx, p_ = sp.symbols('dB c_n c0 g_x p')
boost = lambda Ph, KK: sp.expand(T_*Ph.diff(X_) + KK*X_*(Ph.diff(T_) - dB) - cn)
assert boost(c0_ + dB*T_, K).subs(cn, 0) == 0            # Phi = dB T passes boosts and space translation
# At K=0 space translation does not fix dPhi/dT: any f(T) passes (abstract needs K>0).
fT = sp.Function('f')(T_)
assert sp.expand(boost(fT, 0).subs(cn, 0)) == 0
# With that split dE = -dB and d(E+B) = 0, so the release law is unchanged.
dE_ = -(c0_ + dB*T_).diff(T_)
assert dE_ == -dB and dE_ + dB == 0

# 9. Three-body witness needs a positive definite W (det of the mixed block).
m1_, m2_, ka_ = sp.symbols('m1 m2 kappa')
assert sp.Matrix([[m1_, ka_], [ka_, m2_]]).det().subs({m1_: 1, m2_: 1, ka_: 1}) == 0
print('PASS R232 independent review')

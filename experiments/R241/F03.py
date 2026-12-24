"""R241 F03: brackets of free fields with both statistics, both energy signs, both norms."""
import itertools
import sympy as sp

# Scalar Wightman function outside the cone, r = sqrt(x^2 - t^2): Klein-Gordon in 3+1.
r, m = sp.symbols('r m', positive=True)
K0, K1 = sp.Function('K0'), sp.Function('K1')
rules = {sp.diff(K0(m*r), r): -m*K1(m*r),
         sp.diff(K1(m*r), r): -m*K0(m*r) - K1(m*r)/r}
def d_r(f):
    return sp.diff(f, r).subs(rules)
W = m*K1(m*r)/(4*sp.pi**2*r)
kg = -(d_r(d_r(W)) + 3*d_r(W)/r) + m**2*W
assert sp.simplify(kg) == 0
wrong = -(d_r(d_r(W)) + 3*d_r(W)/r) - m**2*W          # control: wrong mass sign
assert sp.simplify(wrong) != 0
assert sp.limit(m*sp.besselk(1, m*r)*r/(4*sp.pi**2), r, 0) == 1/(4*sp.pi**2)

# Dirac: (pslash - m) e^{+ipz} = -(i dslash + m) e^{+ipz}; same operator as for e^{-ipz}.
I = sp.I
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
Z = sp.zeros(2)
g = [sp.diag(1, 1, -1, -1)] + [sp.Matrix(sp.BlockMatrix([[Z, a], [-a, Z]])) for a in s]
p = sp.symbols('p0:4', real=True)
z = sp.symbols('z0:4', real=True)
pz = p[0]*z[0] - p[1]*z[1] - p[2]*z[2] - p[3]*z[3]
pslash = p[0]*g[0] - p[1]*g[1] - p[2]*g[2] - p[3]*g[3]
M = sp.symbols('M', positive=True)
def D(f):
    return sum((g[a]*(I*sp.diff(f, z[a])) for a in range(4)), sp.zeros(4)) + M*f*sp.eye(4)
assert (D(sp.exp(-I*pz)) - (pslash + M*sp.eye(4))*sp.exp(-I*pz)).applyfunc(sp.simplify) == sp.zeros(4)
assert (D(sp.exp(I*pz)) + (pslash - M*sp.eye(4))*sp.exp(I*pz)).applyfunc(sp.simplify) == sp.zeros(4)
# equal-time bosonic spinor bracket 2(i g.grad + M) gamma0 W has a mass term that no derivative cancels:
# trace of gamma0 times (M gamma0) is 4M, and gamma0 gamma^j gamma0 is traceless.
assert (g[0]*(M*g[0])).trace() == 4*M
assert all((g[0]*g[j]*g[0]).trace() == 0 for j in (1, 2, 3))

# Representations of one mode X with [X,X+]_-/+ = eta.
def mode(stat, eta):
    """Return X, X-dagger (metric adjoint), metric on a small space."""
    if stat == 'anti':
        a = sp.Matrix([[0, 1], [0, 0]])
        G = sp.diag(1, eta)
    else:
        n = 5
        a = sp.zeros(n)
        for k in range(n-1):
            a[k, k+1] = sp.sqrt(k+1)
        G = sp.diag(*[eta**k for k in range(n)])
    ad = G.inv()*a.H*G
    return a, ad, G
def bracket(stat, A, B):
    return A*B + B*A if stat == 'anti' else A*B - B*A
def cnum(stat, B):
    k = 2 if stat == 'anti' else 4          # drop the truncation level
    c = B[0, 0]
    assert B[:k, :k] == c*sp.eye(k)
    return c

table = {}
for stat, e, eta in itertools.product(('comm', 'anti'), (1, -1), (1, -1)):
    X, Xd, G = mode('anti' if stat == 'anti' else 'comm', eta)
    assert cnum(stat, bracket(stat, X, Xd)) == eta
    # field operator multiplying e^{+ipz}: creator b+ (e=+1) or annihilator c (e=-1)
    Y, Yd = (Xd, X) if e == 1 else (X, Xd)
    kappa = cnum(stat, bracket(stat, Y, Yd))
    # quanta energy e*E, Hamiltonian e*E*eta*X+X: check Heisenberg and spectrum
    H = e*eta*Xd*X
    assert (H*Xd - Xd*H)[:2, :2] == (e*Xd)[:2, :2]
    assert H[1, 1] == e
    assert G[1, 1] == eta
    # scalar: W*(1 + kappa); spinor: (i d + m) W*(1 - kappa), using the sign above
    table[('scalar', stat, e, eta)] = (1 + kappa) == 0
    table[('spinor', stat, e, eta)] = (1 - kappa) == 0
local = {k for k, v in table.items() if v}
assert {k for k in local if k[3] == 1} == {
    ('scalar', 'comm', 1, 1), ('spinor', 'comm', -1, 1),
    ('spinor', 'anti', 1, 1), ('spinor', 'anti', -1, 1)}
assert ('scalar', 'anti', 1, -1) in local      # ghost
assert ('spinor', 'comm', 1, -1) in local      # negative-norm antiquanta
assert ('scalar', 'anti', 1, 1) not in local   # controls
assert ('spinor', 'comm', 1, 1) not in local

# Observable locality: <p|[rho(x),rho(y)]|q> with rho = phi+ phi and fermion modes (2+2).
def jw(n):
    a = sp.Matrix([[0, 1], [0, 0]]); Zs = sp.diag(1, -1)
    ops = []
    for k in range(n):
        M_ = sp.Matrix([[1]])
        for j in range(n):
            M_ = sp.Matrix(sp.kronecker_product(M_, Zs if j < k else (a if j == k else sp.eye(2))))
        ops.append(M_)
    return ops
a1, a2, b1, b2 = jw(4)
fx = [2+I, 1-3*I]; fy = [1+2*I, -2+I]
gx = [3-I, 1+I]; gy = [-1+4*I, 2]
phi = lambda f, h: f[0]*a1 + f[1]*a2 + h[0]*b1.H + h[1]*b2.H
px, py = phi(fx, gx), phi(fy, gy)
rx, ry = px.H*px, py.H*py
com = rx*ry - ry*rx
def Cf(f1, h1, f2, h2):
    return sum(f1[k]*sp.conjugate(f2[k]) + h1[k]*sp.conjugate(h2[k]) for k in range(2))
Cxy, Cyx = Cf(fx, gx, fy, gy), Cf(fy, gy, fx, gx)
vac = sp.zeros(16, 1); vac[0] = 1
for i, ap in enumerate((a1, a2)):
    for j, aq in enumerate((a1, a2)):
        lhs = ((ap.H*vac).H*com*(aq.H*vac))[0] - int(i == j)*(vac.H*com*vac)[0]
        rhs = sp.conjugate(fx[i])*Cxy*fy[j] - sp.conjugate(fy[i])*Cyx*fx[j]
        assert sp.expand(lhs - rhs) == 0
# control: at equal-time spacelike points C=2W, the matrix element keeps f_p*(x)f_q(y)-f_p*(y)f_q(x)
assert sp.expand(sp.conjugate(fx[0])*fy[1] - sp.conjugate(fy[0])*fx[1]) != 0
# --- added 2026-12-24 after review ---------------------------------------------

# Neutral spin 0 with anticommutators. phi^2 is a number, so use J = i :phi d_t phi:.
a1, a2 = jw(2)
def herm(f):
    A_ = f[0]*a1 + f[1]*a2
    return A_ + A_.H
amp = [[2+I, 1-3*I], [1+2*I, -2+I], [3-I, 1+I], [-1+4*I, 2]]      # phi_x, dphi_x, phi_y, dphi_y
F = [herm(f) for f in amp]
assert (F[0]*F[0] - (F[0]*F[0])[0, 0]*sp.eye(4)).expand() == sp.zeros(4)
def anti_(a, b):
    M_ = (F[a]*F[b] + F[b]*F[a]).expand()
    assert M_ == M_[0, 0]*sp.eye(4)
    return M_[0, 0]
J1, J2 = I*F[0]*F[1], I*F[2]*F[3]
vac2 = sp.Matrix([1, 0, 0, 0])
bra, ket = a1.H*vac2, a2.H*vac2                                     # p = mode 1, q = mode 2
def E_(a, b):
    return sp.conjugate(amp[a][0])*amp[b][1] - sp.conjugate(amp[b][0])*amp[a][1]
lhs = (bra.H*(J1*J2 - J2*J1)*ket)[0]
rhs = -(anti_(1, 2)*E_(0, 3) - anti_(0, 2)*E_(1, 3) + anti_(1, 3)*E_(2, 0) - anti_(0, 3)*E_(2, 1))
assert sp.expand(lhs - rhs) == 0
# equal time, x=(0,0,d), y=0, p = k z, q at rest: only {phi,phi}=2W and {dphi,dphi}=2U survive
k_, d_, W_, U_ = sp.symbols('k d W U', real=True)
En, mm = sp.sqrt(k_**2 + M**2), M
phase = sp.exp(I*k_*d_)                     # coefficient of a_p in phi(x)
fp = [phase, -I*En*phase, 1, -I*En]           # amplitudes of momentum p
fq = [1, -I*mm, 1, -I*mm]
def E2(a, b):
    return sp.conjugate(fp[a])*fq[b] - sp.conjugate(fp[b])*fq[a]
el = -(-2*W_*E2(1, 3) + 2*U_*E2(2, 0))
first = sp.diff(el, k_).subs(k_, 0)
assert sp.simplify(first + 2*I*d_*(mm**2*W_ + U_)) == 0
# U = (m^2 - laplacian) W = W'/r outside the cone, by the radial equation above
assert sp.simplify(m**2*W - (d_r(d_r(W)) + 2*d_r(W)/r) - d_r(W)/r) == 0
val = (sp.besselk(1, 2)*2 - sp.besselk(2, 2))  # m^2 W + W'/r is proportional to md K1 - K2
assert sp.N(val, 30) > sp.Rational(1, 100)

# Spin 1/2 with commutators, equal time: one element in each sector.
p_, = [sp.Symbol('k', positive=True)]
Wd = sp.Symbol('Wd', real=True)
En = sp.sqrt(M**2 + p_**2)
def Cm(sgn):
    return 2*(sgn*I*g[3]*Wd + M*W_*sp.eye(4))*g[0]
N_, t_ = sp.sqrt(En + M), p_/(En + M)
u_p, u_q = N_*sp.Matrix([1, 0, t_, 0]), sp.sqrt(2*M)*sp.Matrix([1, 0, 0, 0])
v_p, v_q = N_*sp.Matrix([t_, 0, 1, 0]), sp.sqrt(2*M)*sp.Matrix([0, 0, 1, 0])
ph_ = sp.exp(-I*p_*d_)
target = -4*I*M*(M*d_*W_ + Wd/M)
for el in (ph_*(u_p.H*Cm(1)*u_q)[0] - (u_p.H*Cm(-1)*u_q)[0],       # particle
           (v_q.H*Cm(1)*v_p)[0] - ph_*(v_q.H*Cm(-1)*v_p)[0]):     # antiparticle
    assert sp.simplify(sp.diff(el, p_).subs(p_, 0).doit() - target) == 0

# Mixed statistics. Modes a1, a2, b1, b2. |n> = (a+)^n |0>, so all numbers stay exact.
def act(k, dagger, state, anti):
    out = {}
    for occ, c in state.items():
        sgn = (-1)**sum(occ[j] for j in range(k) if anti(j, k))
        n, fermion = occ[k], anti(k, k)
        if dagger:
            if fermion and n:
                continue
            new, fac = n+1, 1
        else:
            if not n:
                continue
            new, fac = n-1, n
        o = occ[:k] + (new,) + occ[k+1:]
        out[o] = out.get(o, 0) + c*sgn*fac
    return out
def add(*terms):
    out = {}
    for c, s in terms:
        for o, v in s.items():
            out[o] = out.get(o, 0) + c*v
    return out
# two field components; amplitudes [component][mode]; particle u, antiparticle v
ux, uy = [[2+1j, 1-3j], [1j, 2]], [[1+2j, -2+1j], [3, 1-1j]]
vx, vy = [[3-1j, 1+1j], [1, -2j]], [[-1+4j, 2], [2+2j, 1]]
def rho(u, v, state, anti):
    total = []
    for al in range(2):
        right = add(*[(u[al][i], act(i, False, state, anti)) for i in range(2)],
                    *[(v[al][i], act(2+i, True, state, anti)) for i in range(2)])
        total += [(complex(u[al][i]).conjugate(), act(i, True, right, anti)) for i in range(2)]
        total += [(complex(v[al][i]).conjugate(), act(2+i, False, right, anti)) for i in range(2)]
    return add(*total)
def element(fa, fb, cross, first_mode):
    def anti(j, k):
        if (j < 2) != (k < 2):
            return cross
        return fa if j < 2 else fb
    def one(i):
        occ = [0, 0, 0, 0]; occ[first_mode+i] = 1
        return {tuple(occ): 1}
    s = one(1)
    res = add((1, rho(ux, vx, rho(uy, vy, s, anti), anti)),
              (-1, rho(uy, vy, rho(ux, vx, s, anti), anti)))
    return res.get(next(iter(one(0))), 0)
for cross in (False, True):
    for other in (False, True):
        for stat in (False, True):
            assert element(stat, other, cross, 0) == element(stat, stat, False, 0)   # particle
            assert element(other, stat, cross, 2) == element(stat, stat, False, 2)   # antiparticle
for first_mode in (0, 2):
    assert element(False, False, False, first_mode) != element(True, True, False, first_mode)  # control
print('PASS F03')

"""R237/F01 exact checks: linear coupling of a massless symmetric tensor."""
import itertools
import sympy as sp

# Gauge invariance of the Fierz-Pauli (linearized Einstein) operator in momentum space
eta = sp.diag(-1, 1, 1, 1)
k = sp.Matrix(sp.symbols('k0:4'))
ku = eta * k
k2 = (k.T * ku)[0]
R4 = range(4)

def sym(prefix):
    s = {(i, j): sp.Symbol(f'{prefix}{i}{j}') for i in R4 for j in R4 if i <= j}
    return sp.Matrix(4, 4, lambda i, j: s[(min(i, j), max(i, j))])

def G1(h):
    """Linearized Einstein tensor G_{mn} for exp(i k x)."""
    hud = eta * h
    tr = hud.trace()
    khk = (ku.T * h * ku)[0]
    v = h * ku
    Ric = sp.Matrix(4, 4, lambda m, n: (-(k[m]*v[n] + k[n]*v[m]) + k2*h[m, n] + k[m]*k[n]*tr) / 2)
    R = (eta * Ric).trace()
    return Ric - eta * R / 2

h = sym('h')
E = G1(h)
assert all(sp.expand(x) == 0 for x in E * ku)                      # Bianchi identity
xi = sp.Matrix(sp.symbols('x0:4'))
assert all(sp.expand(x) == 0 for x in G1(k*xi.T + xi*k.T))          # gauge invariance

# Exchange lemma for potential couplings: kappa-weighted non-conservation
N = 3
phi = sp.symbols('f1:4')
dphi = sp.symbols('d1:4')            # one component of d^nu phi_a, free data
kap = sp.symbols('c1:4')
ki, g = sp.symbols('ci g')
V = g * phi[0] * phi[1] * phi[2]
Q = [sp.diff(V, phi[a]) * dphi[a] for a in range(N)] + [-sum(sp.diff(V, phi[a])*dphi[a] for a in range(N))]
assert sp.expand(sum(Q)) == 0
cond = sp.expand(sum(c * q for c, q in zip(list(kap) + [ki], Q)))
eqs = sp.Poly(cond, *phi, *dphi).coeffs()
sol = sp.solve(eqs, kap, dict=True)
assert sol == [{kap[0]: ki, kap[1]: ki, kap[2]: ki}]

def rank_of(qs, variables):
    polys = [sp.Poly(q, *variables) for q in qs]
    mons = sorted({m for p in polys for m in p.monoms()})
    return sp.Matrix([[p.as_expr().as_poly(*variables).coeff_monomial(m) for p in polys] for m in mons]).rank()

assert rank_of(Q, phi + dphi) == len(Q) - 1
# negative control: decoupled sectors (V = V1 + V2) give rank N - 2 and two constants
p, d = sp.symbols('p1:5'), sp.symbols('e1:5')
V12 = p[0]**2 * p[1]**2 + p[2]**2 * p[3]**2
Qa = [sp.diff(V12, p[a]) * d[a] for a in range(4)]
Qi1 = -sum(Qa[0:2])
Qi2 = -sum(Qa[2:])
assert rank_of(Qa + [Qi1, Qi2], p + d) == 6 - 2

# Species with different cones: J = sum kappa_a eta_a^{-1} T_a needs one cone and one kappa
ka, kb, ca, cb = sp.symbols('ka kb ca cb', positive=True)
inv = lambda c: sp.diag(-1/c**2, 1, 1, 1)
diff = ka * inv(ca) - kb * inv(cb)
s = sp.solve([diff[0, 0], diff[1, 1]], [kb, cb], dict=True)
assert s == [{kb: ka, cb: ca}]

# Curvature coupling h R1 phi^2 is gauge invariant and has no monopole charge
r = sp.symbols('r', positive=True)
f = sp.exp(-r**2)                       # a localized static profile
lap = sp.diff(r**2 * sp.diff(f, r), r) / r**2
assert sp.integrate(sp.simplify(4*sp.pi*r**2 * lap), (r, 0, sp.oo)) == 0
assert sp.integrate(4*sp.pi*r**2 * f, (r, 0, sp.oo)) != 0
Tid = (eta*k2 - k*k.T)                  # identically conserved term (lower indices)
assert all(sp.expand(x) == 0 for x in Tid * ku)

# TDiff: a kinetic term for the trace is invariant only for transverse xi
trace = lambda m: (eta * m).trace()
gauge = k*xi.T + xi*k.T
assert sp.expand(trace(gauge) - 2*(ku.T*xi)[0]) == 0
assert sp.expand(trace(gauge)) != 0
assert sp.expand(trace(gauge).subs(xi[0], (k[1]*xi[1]+k[2]*xi[2]+k[3]*xi[3])/k[0])) == 0
# Trace terms: d^nu tr T of a free scalar contains free second derivatives
pd = sp.symbols('p0:4'); H = sym('H'); phi0, m = sp.symbols('phi0 m')
pu = eta*sp.Matrix(pd)
grad_tr = sp.Matrix([-2*sum(pu[a]*H[a, n] for a in R4) - 4*m**2*phi0*pd[n] for n in R4])
assert sp.diff(grad_tr[0], H[0, 1]) != 0      # off-diagonal Hessian is not fixed by the wave equation
# Second order. S^{mn} = M^{mn}_{ab} T^{ab}, M = d g_ab / d h_mn; X = d_m T^{ab} is free up to conservation.
pairs = [(a, b) for a in R4 for b in R4 if a <= b]
Xs = {(m_, p_): sp.Symbol(f'X{m_}{p_[0]}{p_[1]}') for m_ in R4 for p_ in pairs}
X = lambda m_, a, b: Xs[(m_, (min(a, b), max(a, b)))]
cons = [sum(X(m_, m_, b) for m_ in R4) for b in R4]
C, _ = sp.linear_eq_to_matrix(cons, list(Xs.values()))
kernel = C.nullspace()
assert len(kernel) == 36
ann = sp.Matrix.hstack(*kernel).T.nullspace()     # covectors M^{m}_{ab} (fixed n) killing every free X
assert len(ann) == 4                              # M = sym delta^m_(a B_b)
# S = B^n_b T^{mb} symmetric for every symmetric T  =>  B = lambda delta
B = sp.Matrix(4, 4, sp.symbols('B0:16'))
T = sym('T')
anti = (B*T - (B*T).T).applyfunc(sp.expand)
solB = sp.solve(sp.Poly(sum(anti[i, j]*sp.Symbol(f'w{i}{j}') for i in R4 for j in R4 if i < j),
                        *[T[a, b] for a, b in pairs], *[sp.Symbol(f'w{i}{j}') for i in R4 for j in R4 if i < j]).coeffs(),
                list(B), dict=True)
assert len(solB) == 1 and B.subs(solB[0]) == B.subs(solB[0])[0, 0]*sp.eye(4)
# integrability: d_rs(lambda) I = d_mn(lambda) I  =>  d lambda = 0, so g_a = eta_a + kappa_a h exactly
dl = sp.symbols('l0:10')
eqs = [dl[r_]*int(i == j) - dl[i]*int(r_ == j) for i in range(10) for r_ in range(10) for j in range(10)]
assert sp.solve(eqs, dl, dict=True) == [{x: 0 for x in dl}]
# kappa_a (kappa_a eta_a^-1 - kappa_h eta_h^-1) = 0 with kappa_a != 0
kh, ch = sp.symbols('kh ch', positive=True)
diff = ka*inv(ca) - kh*inv(ch)
assert sp.solve([diff[0, 0], diff[1, 1]], [ka, ca], dict=True) == [{ka: kh, ca: ch}]

# Cone of h: the linearized operator of diag(-c_h^2,1,1,1) is divergence free for every c_h
def G1c(h, c):
    g, gi = sp.diag(-c**2, 1, 1, 1), sp.diag(-1/c**2, 1, 1, 1)
    u = gi*k; q2 = (k.T*u)[0]; tr = (gi*h).trace(); v = h*u
    Ric = sp.Matrix(4, 4, lambda m_, n: (-(k[m_]*v[n] + k[n]*v[m_]) + q2*h[m_, n] + k[m_]*k[n]*tr)/2)
    return gi*(Ric - g*(gi*Ric).trace()/2)*gi
assert all(sp.simplify(x) == 0 for x in G1c(sym('h'), ch)*k)
assert G1c(sym('h'), 1) != G1c(sym('h'), 2)

# Species basis: a potential that links two fields can be decoupled after a rotation
f1, f2, u, v = sp.symbols('f1 f2 u v')
pot = (f1 + f2)**4 + (f1 - f2)**4
assert sp.expand(pot.subs({f1: (u + v)/sp.sqrt(2), f2: (u - v)/sp.sqrt(2)}, simultaneous=True)) == 4*u**4 + 4*v**4
assert sp.expand(pot).coeff(f1, 2) != 0
# Interacting species: M annihilates divergence-free shifts, so M X = B div X; the same M = lambda follows.
# Force terms need d_i(2 dW/dh - kappa_p g_p^-1 W) = 0 for every field i of species p.
hh = sym('j'); kq = sp.Symbol('kq', positive=True)
g = eta + kq*hh
point = {hh[a, b]: 0 for a in R4 for b in R4}
for a, b in [(0, 0), (1, 1), (0, 1), (2, 3)]:
    dw = sp.diff(sp.sqrt(-g.det()), hh[a, b]).subs(point)
    mult = 1 if a == b else 2                       # h_ab and h_ba are one variable
    assert sp.simplify(dw - mult*(kq/2)*eta[a, b]) == 0   # W = sqrt(-g) V satisfies it with g_p = g
# two interacting species need kappa_p g_p^-1 = kappa_q g_q^-1: equal under g_p(0) = diag(-c_p^2,1,1,1)
kb2, cb2 = sp.symbols('kb2 cb2', positive=True)
d2 = ka*inv(ca) - kb2*inv(cb2)
assert sp.solve([d2[0, 0], d2[1, 1]], [kb2, cb2], dict=True) == [{kb2: ka, cb2: ca}]
print('F01 ok')

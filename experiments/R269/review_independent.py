"""Reviewer's exact checks for R269. No import of the author's code.

Signature (-,+,+,+), c = 1. Fields are complex Fourier amplitudes q(t) exp(i k z).
"""
import sympy as sp

t = sp.symbols("t", real=True)
k = sp.symbols("k", positive=True)
eta = sp.diag(-1, 1, 1, 1)
I = sp.I

# ---------------- spin 1 ----------------
al, be, ga = sp.symbols("alpha beta gamma", real=True)


def lag_vec(A, dA):
    """A[mu] lower amplitudes, dA their time derivatives; returns L(s) with s marking d/dt."""
    s = sp.Symbol("s")
    D = [[0] * 4 for _ in range(4)]
    for m in range(4):
        D[0][m], D[3][m] = s * dA[m], I * k * A[m]
    Dc = [[sp.conjugate(x.subs(s, 1) if hasattr(x, "subs") else x) * (s if i == 0 else 1)
           for x in D[i]] for i in range(4)]
    F = [[D[m][n] - D[n][m] for n in range(4)] for m in range(4)]
    Fc = [[Dc[m][n] - Dc[n][m] for n in range(4)] for m in range(4)]
    FF = sum(eta[m, m] * eta[n, n] * Fc[m][n] * F[m][n] for m in range(4) for n in range(4))
    div = sum(eta[m, m] * D[m][m] for m in range(4))
    divc = sum(eta[m, m] * Dc[m][m] for m in range(4))
    sq = sum(eta[m, m] * sp.conjugate(A[m]) * A[m] for m in range(4))
    return s, sp.expand(-al / 4 * FF - be / 2 * divc * div - ga / 2 * sq)


def energy(s, L):
    return sp.expand(L.coeff(s, 2) - L.coeff(s, 0))


A = sp.symbols("A0:4", real=True)
dA = sp.symbols("dA0:4", real=True)
s, L = lag_vec(A, dA)
E = energy(s, L)
# beta != 0: phi = A0 has kinetic coefficient -beta/2 and gradient coefficient -(alpha k^2 + gamma)/2
assert E.coeff(dA[0], 2) == -be / 2
assert sp.expand(E.coeff(A[0], 2) + al * k**2 / 2 + ga / 2) == 0
# transverse part
assert sp.expand(E.coeff(dA[1], 2) - al / 2) == 0 and sp.expand(E.coeff(A[1], 2) - al * k**2 / 2 - ga / 2) == 0
# so for beta<0, alpha>0, gamma=0 the static A0 has negative energy; for beta>0 the velocity does.
assert E.subs({be: -1, al: 1, ga: 0, A[0]: 1, A[1]: 0, A[2]: 0, A[3]: 0,
               **{d: 0 for d in dA}}).is_negative

# Residue at a massless pole: eta + g kk (k null) has determinant -1 for every g, so it is indefinite.
g, k0 = sp.symbols("g k0", real=True)
kn = sp.Matrix([-k0, 0, 0, k0])
assert sp.expand((eta + g * kn * kn.T).det()) == -1
# Exchange of P_T/P1 + P_L/P0 with P1 = z R, P0 = z Q
z, R, Q = sp.symbols("z R Q")
kk = sp.Symbol("kk")
assert sp.simplify((-kk / z) / (z * R) + (kk / z) / (z * Q) - kk / z**2 * (1 / Q - 1 / R)) == 0

# ---------------- spin 2 ----------------
a, b, c, d, m1, m2 = sp.symbols("a b c d mu1 mu2", real=True)


def lag(h, dh, b_=b, c_=c, d_=d, mu1=m1, mu2=m2):
    s = sp.Symbol("s")
    D = [sp.zeros(4) for _ in range(4)]
    Dc = [sp.zeros(4) for _ in range(4)]
    hc = h.conjugate()
    D[0], Dc[0] = s * dh, s * dh.conjugate()
    D[3], Dc[3] = I * k * h, -I * k * hc
    up = lambda m, n: eta[m, m] * eta[n, n]
    T1 = sum(eta[l, l] * up(m, n) * Dc[l][m, n] * D[l][m, n]
             for l in range(4) for m in range(4) for n in range(4))
    div = [sum(eta[m, m] * D[m][m, n] for m in range(4)) for n in range(4)]
    divc = [sum(eta[m, m] * Dc[m][m, n] for m in range(4)) for n in range(4)]
    T2 = sum(eta[n, n] * divc[n] * div[n] for n in range(4))
    tr = sum(eta[m, m] * h[m, m] for m in range(4))
    trc = sp.conjugate(tr)
    dtr = [sum(eta[m, m] * D[l][m, m] for m in range(4)) for l in range(4)]
    dtrc = [sum(eta[m, m] * Dc[l][m, m] for m in range(4)) for l in range(4)]
    T3 = sum(eta[n, n] * (divc[n] * dtr[n] + div[n] * dtrc[n]) for n in range(4)) / 2
    T4 = sum(eta[l, l] * dtrc[l] * dtr[l] for l in range(4))
    nn = sum(up(m, n) * hc[m, n] * h[m, n] for m in range(4) for n in range(4))
    return s, sp.expand(a * T1 + b_ * T2 + c_ * T3 + d_ * T4 - mu1 * nn / 2 - mu2 * trc * tr / 2)


def S(i, j):
    M = sp.zeros(4)
    M[i, j] = M[j, i] = 1
    return M


# helicity 1: h0x = v, hzx = i w
v, w_, dv, dw = sp.symbols("v w dv dw", real=True)
s, L = lag(v * S(0, 1) + I * w_ * S(3, 1), dv * S(0, 1) + I * dw * S(3, 1), mu1=0)
H = energy(s, L)
assert sp.expand(H - 2 * ((2 * a + b) * dv**2 - 2 * a * dw**2 + 2 * a * k**2 * v**2
                          - (2 * a + b) * k**2 * w_**2) / 2) == 0

# Energy split for the massless TDiff theory, any time dependence of the gauge part.
kap = sp.symbols("kappa", negative=True)
nu = sp.symbols("nu", positive=True)
msq = -nu / (2 * kap)
om = sp.sqrt(k**2 + msq)
p1, p2, q1, q2, c1, c2 = sp.symbols("p1 p2 q1 q2 c1 c2", real=True)
f = [sp.Function(f"f{i}", real=True)(t) for i in range(4)]
tt = (p1 * sp.cos(k * t) + p2 * sp.sin(k * t)) * (S(1, 1) - S(2, 2)) \
    + (q1 * sp.cos(k * t) + q2 * sp.sin(k * t)) * S(1, 2)
sig = c1 * sp.cos(om * t) + c2 * sp.sin(om * t)


def grad(x):  # covector of derivatives
    return [sp.diff(x, t), 0, 0, I * k * x]


def gauge(xi):
    return sp.Matrix(4, 4, lambda m, n: grad(xi[n])[m] + grad(xi[m])[n])


def trace(h):
    return sum(eta[m, m] * h[m, m] for m in range(4))


def E_sigma(x):
    return -kap * (sp.diff(x, t)**2 + k**2 * x**2) + nu * x**2 / 2


def total_energy(h, **kw):
    s, L = lag(h, h.diff(t), **kw)
    return energy(s, L)


# c != a (Diff frame): general gauge xi(t) with arbitrary divergence, scalar solution dd sigma/m^2
hs = sp.Matrix(4, 4, lambda m, n: grad(grad(sig)[n])[m] / msq)
assert sp.simplify(trace(hs) - sig) == 0
diff_kw = dict(b_=-2 * a, c_=2 * a, d_=-a + kap, mu1=0, mu2=nu)
# TDiff gauge: xi0 fixed up to divergence: d_mu xi^mu = -xi0' + i k xi3 = 0
chi = f[3]
xi_T = [I * k * chi, f[1], f[2], sp.diff(chi, t)]
assert sp.simplify(-sp.diff(xi_T[0], t) + I * k * xi_T[3]) == 0
h = tt + gauge(xi_T) + hs
resid = total_energy(h, **diff_kw) - total_energy(tt, **diff_kw) - E_sigma(sig)
assert sp.simplify(sp.expand(resid.doit())) == 0

# c = a (Weyl frame): scalar solution eta sigma/4
wt_kw = dict(b_=-2 * a, c_=a, d_=-3 * a / 8 + kap, mu1=0, mu2=nu)
h = tt + gauge(xi_T) + eta * sig / 4
resid = total_energy(h, **wt_kw) - total_energy(tt, **wt_kw) - E_sigma(sig)
assert sp.simplify(sp.expand(resid.doit())) == 0
# TT energy is positive for a<0
assert sp.simplify(total_energy(tt, **wt_kw) + 2 * a * k**2 * (p1**2 + p2**2 + q1**2 + q2**2)) == 0

# Sign of the trace equation: at fixed k the scalar obeys omega^2 = k^2 - nu/(2 kappa),
# i.e. 2 kappa box h + nu h = 0 (F01 4.2 had a minus sign before the first review round).
box = lambda x: -sp.diff(x, t, 2) - k**2 * x
assert sp.simplify(2 * kap * box(sig) + nu * sig) == 0
assert sp.simplify(2 * kap * box(sig) - nu * sig) != 0

# Massive spin 0 with b=-2a: the velocity matrix is never positive (healthy) definite.
n, tr_, dn, dtr_ = sp.symbols("n T dn dT", real=True)
e_n, e_T = sp.diag(1, 0, 0, 0), sp.diag(0, 1, 1, 1) / 3
s, L = lag(n * e_n + tr_ * e_T, dn * e_n + dtr_ * e_T, b_=-2 * a)
K = sp.hessian(L.coeff(s, 2), (dn, dtr_)) / 2
kappa = d + a / 2 - c / 2 + 3 * c**2 / (8 * a)
assert sp.simplify(K.det() + sp.Rational(2, 3) * a * kappa) == 0
# K_nn = -kappa + 3 (2a-c)^2/(8a) = a - c - d.  It equals -kappa only at c = 2a.
# For a<0 it is <= -kappa, so kappa>0 gives a negative definite K and kappa<0 an indefinite one.
assert sp.simplify(K[0, 0] - (-kappa + 3 * (2 * a - c)**2 / (8 * a))) == 0
assert sp.simplify((K[0, 0] + kappa).subs({a: -1, c: 0})) != 0
# kappa = 0: K has rank one and is negative semidefinite. A scalar pole (a ghost) survives
# unless the mass form vanishes on the null direction.
K0 = K.subs(d, -a / 2 + c / 2 - 3 * c**2 / (8 * a))
assert sp.simplify(K0.det()) == 0
M = sp.hessian(L.subs(s, 0).subs(k, 0), (n, tr_)) / 2
for c_, null, fp in [(2 * a, sp.Matrix([1, 0]), -m1), (a, sp.Matrix([1, -3]), -m1 / 4)]:
    assert sp.simplify(K0.subs(c, c_) * null) == sp.zeros(2, 1)
    assert sp.solve((null.T * M * null)[0], m2) == [fp]
# Weyl case at mu2 = -mu1/4: the null direction drops out completely, the ghost remains.
assert sp.simplify(M.subs(m2, -m1 / 4) * sp.Matrix([1, -3])) == sp.zeros(2, 1)
assert sp.simplify(K0[1, 1].subs(c, a) - a / 24) == 0

# Helicity-2-only: two different kinetic classes carry an h^2 term (c=2a and c=a).
base = S(1, 1) - S(2, 2) + eta


def L_at(c_, d_):
    s, L = lag(base, sp.zeros(4), b_=-2 * a, c_=c_, d_=d_, mu1=0, mu2=nu)
    return L.subs(s, 1)


h_any = gauge([f[0], f[1], f[2], f[3]])  # not divergence free
for c_, d_, invariant in [(2 * a, -a, True), (a, -3 * a / 8, False)]:
    s, L = lag(h_any, h_any.diff(t), b_=-2 * a, c_=c_, d_=d_, mu1=0, mu2=0)
    assert (sp.simplify(energy(s, L).doit()) == 0) == invariant

# ---------------- interaction ----------------
phi, ax, lam, rho, X = sp.symbols("phi a lambda rho X", real=True)
X_ = ax**2 - phi**2
Ephi = phi * 6 * lam * phi * X_**2 + lam * X_**3
assert sp.expand(Ephi - lam * X_**2 * (ax**2 + 5 * phi**2)) == 0
# constraint rho = 6 lambda phi X^2 is not monotonic in phi: several roots at small rho
assert sp.factor(sp.diff(phi * X_**2, phi) - (ax**2 - phi**2) * (ax**2 - 5 * phi**2)) == 0
roots = sp.Poly(phi * (1 - phi**2)**2 - sp.Rational(1, 10), phi).count_roots()
assert roots == 3
# Any analytic massless potential V' = c X^n (n>=1): V''/V' = n/X > 0 for X>0, whatever the sign of c.
cc = sp.symbols("cc", real=True, nonzero=True)
for nn in (1, 2, 3):
    Vp = cc * X**nn
    assert sp.simplify(sp.diff(Vp, X) / Vp - nn / X) == 0
# characteristic V' k.k + 2 V'' (A.k)^2 = 0 on spatial A=(0,x): omega^2 = (1+2n) k_x^2 + k_perp^2
om2, kx, kp = sp.symbols("om2 kx kp", positive=True)
for nn in (1, 2, 3):
    X0 = ax**2
    eq = cc * X0**nn * (-om2 + kx**2 + kp**2) + 2 * nn * cc * X0**(nn - 1) * (ax * kx)**2
    assert sp.expand(sp.solve(eq, om2)[0] - ((1 + 2 * nn) * kx**2 + kp**2)) == 0

# ---------------- relativity countermodel ----------------
# Four scalar oscillators are Lorentz invariant (boost leaves dt^2 - dz^2 form unchanged).
r = sp.symbols("r", real=True)
B = sp.Matrix([[sp.cosh(r), sp.sinh(r)], [sp.sinh(r), sp.cosh(r)]])
m = sp.diag(-1, 1)
assert sp.simplify(B.T * m * B - m) == sp.zeros(2)
# A sound replacement: two sound speeds, positive, no gauge symmetry.
cT, cL, amp = sp.symbols("cT cL amp", positive=True)
longitudinal_static = cL**2 * k**2 * amp**2 / 2  # A = grad(lambda): curl term vanishes, this stays
assert longitudinal_static.is_positive

# ---------------- second round ----------------
# ALLS for the tensor: harmonic-gauge action (b = c = 0, d = -a/2). On waves k = (w,0,0,w)
# obeying k^mu h_mn = k_n tr/2 the form h*.h - |tr|^2/2 (energy ~ -a w^2 times it) is a sum of squares.
e = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"e{min(i, j)}{max(i, j)}", real=True))
ku_ = sp.Matrix([1, 0, 0, 1])                       # contravariant null vector
kl_ = eta * ku_
tre = sum(eta[i, i] * e[i, i] for i in range(4))
cond = [sum(ku_[m_] * e[m_, n_] for m_ in range(4)) - kl_[n_] * tre / 2 for n_ in range(4)]
sol = sp.solve(cond, [e[0, 0], e[0, 1], e[0, 2], e[1, 1]], dict=True)[0]
form = sum(eta[i, i] * eta[j, j] * e[i, j]**2 for i in range(4) for j in range(4)) - tre**2 / 2
assert sp.expand(form.subs(sol) - ((e[1, 1] - e[2, 2])**2 / 2).subs(sol) - 2 * e[1, 2]**2) == 0
assert form.subs({x: (1 if x == e[0, 1] else 0) for x in e.free_symbols}) < 0   # without the condition

# Two-speed witnesses. If A0 is kept as a component but absent from the action, its field
# equation is identically zero and dA0 = d_t lambda is a trivial gauge shift. A healthy own
# term (1/2) A0dot^2 - c0^2/2 |grad A0|^2 removes this and keeps all four components.
A0, dA0, c0 = sp.symbols("A0 dA0 c0", real=True)
own = dA0**2 / 2 - c0**2 * k**2 * A0**2 / 2
assert sp.diff(own, A0) != 0
# Tensor witness: TT speed^2 is c^2, the longitudinal one is c^2 + cp^2. At cp = 0 there is one
# speed, the components are relativistic scalars, and relativity is not broken.
ct, cp = sp.symbols("c cp", positive=True)
grad_form = lambda H: (ct**2 * k**2 * sum(x**2 for x in H) + cp**2 * k**2 * sum(x**2 for x in H[2, :])) / 2
tt_, ll_ = sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]]), sp.diag(0, 0, 1)
speed = lambda H: sp.simplify(2 * grad_form(H) / (k**2 * sum(x**2 for x in H)))
assert speed(tt_) == ct**2 and speed(ll_) == ct**2 + cp**2

# Converse: the Stueckelberg mass term is invariant and gives a mass.
a_mu, d_th, d_lam = sp.symbols("a_mu d_theta d_lambda")
assert sp.expand(((a_mu + d_lam) - (d_th + d_lam))**2 - (a_mu - d_th)**2) == 0

print("PASS R269 review")

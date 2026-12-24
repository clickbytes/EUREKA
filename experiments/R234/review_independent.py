"""R234 reviewer: independent exact checks of the points raised in review.md."""
import sympy as sp

I = sp.I
t, x, y = sp.symbols("t x y", real=True)
vx, vy, ax, ay, bx, by, kx, ky = sp.symbols("vx vy ax ay bx by kx ky", real=True)
mu, beta = sp.symbols("mu beta", positive=True)
X, V, K = sp.Matrix([x, y]), sp.Matrix([vx, vy]), sp.Matrix([kx, ky])

# F02 (1): anisotropic mass breaks the rotation law of RAY, not only ISO
M, R = sp.diag(1, 2), sp.Matrix([[0, -1], [1, 0]])
# R B_v R^-1 has phase (Mv).(R^-1 x); B_{Rv} has phase (M R v).x
d = sp.expand((M * V).dot(R.T * X) - (M * R * V).dot(X))
assert d != 0 and (sp.diff(d, x) != 0 or sp.diff(d, y) != 0)

# F02 (1, repair): drift g = k^2/2mu + b.k keeps DEN and the t=0 group law
b = sp.Matrix([bx, by])
g = lambda p: p.dot(p) / (2 * mu) + b.dot(p)
phase = mu * V.dot(X) - (mu * V.dot(V) / 2 + mu * b.dot(V)) * t + K.dot(X - V * t) - g(K) * t
knew = sp.Matrix([sp.diff(phase, x), sp.diff(phase, y)])
assert sp.expand(-sp.diff(phase, t) - g(knew)) == 0
assert g(R * K) != g(K)

# F02 (2): pure gauge with radial lambda keeps boosts and rotations, breaks translations
lam = lambda px, py: sp.sqrt(1 + px**2 + py**2)
def residual(S):
    """(i d_t - G) exp(iS) / exp(iS) for G = (-i grad - grad lambda)^2 / 2mu."""
    out = -sp.diff(S, t)
    for q in (x, y):
        p = sp.diff(S, q) - sp.diff(lam(x, y), q)
        out -= (p**2 - I * sp.diff(p, q)) / (2 * mu)
    return sp.expand(out)

free = lambda px, py: kx * px + ky * py - (kx**2 + ky**2) * t / (2 * mu)
sol = lam(x, y) + free(x, y)
assert residual(sol) == 0
xs, ys = x - vx * t, y - vy * t
theta = mu * (vx * x + vy * y - (vx**2 + vy**2) * t / 2) + lam(x, y) - lam(xs, ys)
boosted = theta + sol.subs({x: xs, y: ys}, simultaneous=True)
assert residual(boosted) == 0
moved = sol.subs({x: x - ax}, simultaneous=True)
pt0 = {x: 0, y: 0, ax: 1, kx: 1, ky: 0, mu: 1, t: 0}
assert residual(moved).subs(pt0).evalf() != 0
assert lam(*(R * X)) == lam(x, y)

# F02 (3): two real components with rotations are complex linear without boosts
a = sp.symbols("a0:4", real=True)
b_ = sp.symbols("b0:4", real=True)
A = sp.Matrix(2, 2, [a[i] + I * b_[i] for i in range(4)])
# A(k) anti-Hermitian, A(-k)=conj A(k), and A(-k)=A(k) by rotations
eqs = list(A + A.H) + list(A.conjugate() - A)
s = sp.solve([sp.re(e) for e in eqs] + [sp.im(e) for e in eqs], a + b_, dict=True)[0]
J = sp.Matrix([[0, -1], [1, 0]])
assert (A.subs(s) * J - J * A.subs(s)).expand() == sp.zeros(2)
assert A.subs(s) != sp.zeros(2)
# three real components: no real J with J^2 = -1, since det(J)^2 = det(-1) = -1
assert (-sp.eye(3)).det() == -1

# F03 (1): a scalar phase has no Galilean g; the covector law forces K > 0
k, v, Ks, C = sp.symbols("k v K C", real=True)
gf = sp.Function("g")
assert sp.expand(gf(k) - v * k - gf(k)) == -v * k        # K=0: defect is -v k
sol_g2 = k**2 / Ks + C                                   # from K g g' = k
assert sp.simplify(Ks * sp.sqrt(sol_g2) * sp.diff(sp.sqrt(sol_g2), k) - k) == 0
assert sol_g2.subs({Ks: -1, C: 4, k: 3}) < 0             # K<0: not real for all k

# F03 (2): invariant norm of a scalar field in terms of its Fourier coefficient
# 1+1 boost: psi'(x')=psi(x) gives a'(k') dk' = a(k) dk and dk'/dk = w'/w
u, m = sp.symbols("u", real=True), sp.symbols("m", positive=True)
w = sp.sqrt(k**2 + m**2)
gam = 1 / sp.sqrt(1 - u**2)
kp = gam * (k - u * w)
jac = sp.diff(kp, k)
wp = gam * (w - u * k)
assert sp.simplify(jac - wp / w) == 0
amp = 1 / jac                                            # a'(k')/a(k)
pt = {u: sp.Rational(3, 5), k: 2, m: 1}
assert sp.simplify((wp * amp**2 * jac / w - 1).subs(pt)) == 0        # int 2w|a|^2 dk
assert sp.simplify((amp**2 * jac / wp * w - 1).subs(pt)) != 0        # int |a|^2/2w dk

# F03 (3): trace argument covers distinct masses with k-dependent mixing
s_ = sp.symbols("s", real=True)
T = sp.sqrt(s_**2 + 1) + sp.sqrt(s_**2 + 4)
assert sp.limit(T / s_, s_, sp.oo) == 2 and sp.limit(T / s_, s_, -sp.oo) == -2

# F04: the minimal form implies KIN, so KIN is equivalent to the conclusion
f = sp.Function("f")(x, y)
Ax, Ay, A0 = [sp.Function(n)(x, y) for n in ("Ax", "Ay", "A0")]
Vx = lambda h: (-I * sp.diff(h, x) - Ax * h) / mu
Vy = lambda h: (-I * sp.diff(h, y) - Ay * h) / mu
G = lambda h: mu * (Vx(Vx(h)) + Vy(Vy(h))) / 2 + A0 * h
vel = lambda h: I * (G(x * h) - x * G(h))
assert sp.simplify(vel(f) - Vx(f)) == 0
assert sp.simplify(x * vel(f) - vel(x * f) - I * f / mu) == 0
# units and sign: the symbol of G + beta F^2 degenerates for beta < 0
B = sp.symbols("B", positive=True)
sym = (kx**2 + ky**2) * (1 / (2 * mu) - beta * B**2 / mu**2)
assert sym.subs(B, sp.sqrt(mu / (2 * beta))) == 0

# F05: joint log equation signals with a local unitary at A; no collapse needed
tau = sp.symbols("tau", real=True)
r = sp.Rational
E = [[r(3, 5), r(4, 5)], [r(-4, 5), r(3, 5)]]            # rows e_a(b)
Psi = [[E[a_][n] / sp.sqrt(2) for n in range(2)] for a_ in range(2)]
ev = [[z * sp.exp(I * tau * sp.log(z**2)) for z in row] for row in Psi]
sy = sum(2 * sp.im(sp.expand_complex(sp.conjugate(row[0]) * row[1])) for row in ev)
assert sp.simplify(sy - r(24, 25) * sp.sin(tau * sp.log(r(16, 9)))) == 0
# control: without A's rotation the two joint phases are equal
diag = [[1 / sp.sqrt(2), 0], [0, 1 / sp.sqrt(2)]]
assert sum(sp.conjugate(row[0]) * row[1] for row in diag) == 0
# Second round: TRA stays NEEDED if RAY is read at every t (x-independent phases)
cc = sp.symbols("cc", real=True, nonzero=True)
Lq = lambda px, py: cc * (px**2 + py**2) / 2
def resid_q(S):
    out = -sp.diff(S, t)
    for q in (x, y):
        p = sp.diff(S, q) - sp.diff(Lq(x, y), q)
        out -= (p**2 - I * sp.diff(p, q)) / (2 * mu)
    return sp.expand(out)

xs, ys = x - vx * t, y - vy * t
base = Lq(x, y) + kx * x + ky * y - (kx**2 + ky**2) * t / (2 * mu)
th = mu * (vx * x + vy * y - (vx**2 + vy**2) * t / 2) + Lq(x, y) - Lq(xs, ys)
assert resid_q(base) == 0
assert resid_q(th + base.subs({x: xs, y: ys}, simultaneous=True)) == 0
comm = sp.expand(th.subs({x: x - ax, y: y - ay}, simultaneous=True) - th)
assert sp.diff(comm, x) == 0 and sp.diff(comm, y) == 0 and sp.diff(comm, t) != 0
assert resid_q(base.subs(x, x - 1)) != 0                 # translation is no symmetry

# Second round: F04 boost is not a plain conjugation of the generator
fn = sp.Function("h")(x)
a_, a0_ = sp.Function("a")(x), sp.Function("a0")(x)
Gm = lambda h, A, A0: (-sp.diff(h, x, 2) + I * sp.diff(A * h, x) + I * A * sp.diff(h, x) + A**2 * h) / (2 * mu) + A0 * h
ph = sp.exp(I * mu * vx * x)                             # t = 0
lhs = Gm(fn, a_, a0_ + vx * a_)
conj = ph * Gm(fn / ph, a_, a0_)
extra = vx * (-I * sp.diff(fn, x)) - mu * vx**2 * fn / 2
assert sp.simplify(sp.expand(lhs - conj - extra)) == 0

print("PASS R234 review")

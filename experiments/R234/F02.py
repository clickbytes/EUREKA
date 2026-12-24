"""R234/F02: exact checks for the Galilean free particle."""
import sympy as sp

t = sp.symbols("t", real=True)
mu = sp.symbols("mu", nonzero=True, real=True)
E0 = sp.symbols("E0", real=True)
x = sp.Matrix(sp.symbols("x1:4", real=True))
k = sp.Matrix(sp.symbols("k1:4", real=True))
v = sp.Matrix(sp.symbols("v1:4", real=True))

def mismatch(g, M):
    """Boost a plane wave with phase (Mv).x - vMv t/2; return dispersion error."""
    q = M * v
    phase = q.dot(x) - v.dot(q) * t / 2 + k.dot(x - v * t) - g(k) * t
    knew = sp.Matrix([sp.diff(phase, xi) for xi in x])
    w = -sp.diff(phase, t)
    return sp.expand(w - g(knew))

free = lambda p: p.dot(p) / (2 * mu) + E0
assert sp.simplify(mismatch(free, mu * sp.eye(3))) == 0
# negative controls
assert sp.simplify(mismatch(lambda p: p.dot(p) ** 2, mu * sp.eye(3))) != 0
assert sp.simplify(mismatch(free, 2 * mu * sp.eye(3))) != 0
assert sp.simplify(mismatch(free, sp.zeros(3))) != 0
# ROT countermodel: drift g = k^2/2mu + b.k; boost phase gains -mu b.v t
bv = sp.Matrix(sp.symbols("b1:4", real=True))
drift = lambda p: p.dot(p) / (2 * mu) + bv.dot(p)
ph = mu * v.dot(x) - (mu * v.dot(v) / 2 + mu * bv.dot(v)) * t + k.dot(x - v * t) - drift(k) * t
knew = sp.Matrix([sp.diff(ph, xi) for xi in x])
assert sp.expand(-sp.diff(ph, t) - drift(knew)) == 0
assert sp.expand(ph.subs(t, 0) - mu * v.dot(x) - k.dot(x)) == 0   # free operators at t=0
# an anisotropic mass does NOT keep the rotation law (first version was wrong)
M, R = sp.diag(1, 2, 3), sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
assert sp.expand((M * v).dot(R.T * x) - (M * R * v).dot(x)) != 0
# TRA countermodel: quadratic pure gauge (two coordinates)
Cq = sp.symbols("C", nonzero=True, real=True)
Lam = lambda px, py: Cq * (px**2 + py**2) / 2
def resid(S):
    out = -sp.diff(S, t)
    for q in (x[0], x[1]):
        p = sp.diff(S, q) - sp.diff(Lam(x[0], x[1]), q)
        out -= (p**2 - sp.I * sp.diff(p, q)) / (2 * mu)
    return sp.expand(out)

sol0 = Lam(x[0], x[1]) + k[0] * x[0] + k[1] * x[1] - (k[0]**2 + k[1]**2) * t / (2 * mu)
assert resid(sol0) == 0
sh = {x[0]: x[0] - v[0] * t, x[1]: x[1] - v[1] * t}
theta = mu * (v[0] * x[0] + v[1] * x[1] - (v[0]**2 + v[1]**2) * t / 2) + Lam(x[0], x[1]) - Lam(sh[x[0]], sh[x[1]])
assert resid(theta + sol0.subs(sh, simultaneous=True)) == 0
assert sp.diff(theta, x[0], 2) == 0 and sp.diff(theta, x[1], 2) == 0   # linear in x at every t
moved = resid(sol0.subs(x[0], x[0] - 1))
assert abs(moved.subs({x[0]: 0, x[1]: 0, k[0]: 1, k[1]: 0, mu: 1, t: 0, Cq: 1}).evalf()) > 0.1
# equation (*) with c(v) = -mu v^2/2 + mu v^2 ... computed
c = sp.expand(free(k) - free(k - mu * v) - (k - mu * v).dot(v))
assert not any(c.has(ki) for ki in k)
# Bargmann phase B T_a B^-1 T_a^-1
a = sp.Matrix(sp.symbols("a1:4", real=True))
f = sp.Function("f")
S = lambda y: mu * v.dot(y)
s0 = f(*x)
s1 = s0.subs({x[i]: x[i] + a[i] for i in range(3)}, simultaneous=True)   # T_a^-1
s2 = sp.exp(-sp.I * S(x)) * s1                                           # B^-1
s3 = s2.subs({x[i]: x[i] - a[i] for i in range(3)}, simultaneous=True)   # T_a
s4 = sp.exp(sp.I * S(x)) * s3                                            # B
assert sp.simplify(s4 - sp.exp(sp.I * mu * v.dot(a)) * s0) == 0
# one real component: odd (realness) and even (rotation by pi in a plane) => zero
p1, p2 = sp.symbols("p1 p2", real=True)
coef = sp.symbols("c0:6")
mons = [1, p1, p2, p1**2, p1 * p2, p2**2]
A = sum(ci * m for ci, m in zip(coef, mons))
flip = A.subs({p1: -p1, p2: -p2}, simultaneous=True)
quarter = A.subs({p1: -p2, p2: p1}, simultaneous=True)
eqs = sp.Poly(flip + A, p1, p2).coeffs() + sp.Poly(quarter - A, p1, p2).coeffs()
sol = sp.solve(eqs, coef, dict=True)[0]
assert sp.simplify(A.subs(sol)) == 0
# two real components, rotation invariant: A(k) real antisymmetric, so [A,J]=0
re_ = sp.symbols("r0:4", real=True)
im_ = sp.symbols("i0:4", real=True)
Am = sp.Matrix(2, 2, [re_[n] + sp.I * im_[n] for n in range(4)])
cons = list(Am + Am.H) + list(Am.conjugate() - Am)      # A(-k)=A(k) by rotations
s = sp.solve([sp.re(e) for e in cons] + [sp.im(e) for e in cons], re_ + im_, dict=True)[0]
J = sp.Matrix([[0, -1], [1, 0]])
As = Am.subs(s)
assert As != sp.zeros(2) and (As * J - J * As).expand() == sp.zeros(2)
assert (-sp.eye(3)).det() == -1    # no real J with J^2=-1 for three components
# Re psi obeys a real second-order equation
X = sp.symbols("X", real=True)
kk = sp.symbols("kk", real=True)
u = sp.cos(kk * X - kk**2 * t / (2 * mu))
assert sp.simplify(sp.diff(u, t, 2) + sp.diff(u, X, 4) / (4 * mu**2)) == 0
print("PASS F02")

"""R223/F01: fixed vectors of stabilizers, exact."""
import sympy as sp


def fixed_dim(k, D, reflection=False):
    """Dimension of vectors fixed by the stabilizer of k in SO+(1,D)."""
    eta = sp.diag(-1, *([1] * D))
    syms = sp.symbols(f"x0:{(D + 1) ** 2}")
    X = sp.Matrix(D + 1, D + 1, syms)
    eqs = list(X.T * eta + eta * X) + list(X * k)
    sol = sp.solve(eqs, syms, dict=True)[0]
    X = X.subs(sol)
    free = sorted(X.free_symbols, key=str)
    gens = [X.subs({t: int(t == s) for t in free}) for s in free]
    if reflection:
        R = sp.diag(1, -1)
        assert R * k == k
        gens.append(R - sp.eye(2))
    if not gens:
        return D + 1
    return D + 1 - sp.Matrix.vstack(*gens).rank()


for D in (2, 3, 4):
    assert fixed_dim(sp.Matrix([1] + [0] * D), D) == 1
    assert fixed_dim(sp.Matrix([1, 1] + [0] * (D - 1)), D) == 1
# negative controls: in 1+1 a second vector survives
assert fixed_dim(sp.Matrix([1, 0]), 1) == 2
assert fixed_dim(sp.Matrix([1, 1]), 1) == 2
assert fixed_dim(sp.Matrix([1, 0]), 1, reflection=True) == 1

# explicit 1+1 null map p = alpha k + beta (1,-1)/w, rational boost e^eta = 3
a, b, w = sp.symbols("a b w", positive=True)
r = sp.Integer(3)
B = sp.Matrix([[r + 1 / r, r - 1 / r], [r - 1 / r, r + 1 / r]]) / 2
F = lambda w_: a * sp.Matrix([w_, w_]) + b / w_ * sp.Matrix([1, -1])
assert B * sp.Matrix([w, w]) == sp.Matrix([r * w, r * w])
assert (B * F(w) - F(r * w)).applyfunc(sp.simplify) == sp.zeros(2, 1)
E, p = F(w)
assert sp.simplify(E**2 - p**2 - 4 * a * b) == 0

# null rotation in 2+1 preserves the metric and fixes only n
s = sp.symbols("s")
eta = sp.diag(-1, 1, 1)
n = sp.Matrix([1, 1, 0])
m = sp.Matrix([1, -1, 0]) / 2
e = sp.Matrix([0, 0, 1])
old = sp.Matrix.hstack(n, m, e)
new = sp.Matrix.hstack(n, m + s * e + s**2 / 2 * n, e + s * n)
assert (new.T * eta * new - old.T * eta * old).expand() == sp.zeros(3)

# K=0 massless orbit: E = lam w + b0, p = lam k is equivariant, b0 allowed
lam, b0, k1, k2, u1, u2 = sp.symbols("lam b0 k1 k2 u1 u2")
E = lambda w_: lam * w_ + b0
assert sp.expand(E(w - u1 * k1 - u2 * k2) - (E(w) - u1 * lam * k1 - u2 * lam * k2)) == 0
# K=0 massive: u perpendicular to k leaves k' = k but shifts p by -m u
mb = sp.symbols("m", nonzero=True)
u = sp.Matrix([-k2, k1])
kv = sp.Matrix([k1, k2])
assert u.dot(kv) == 0 and (-mb * u).subs({k1: 1, k2: 0}) != sp.zeros(2, 1)
# shifted phase: k' = L k + q - L q is an action and p = lam (k - q) is equivariant
B2 = sp.Matrix([[r + 1 / r, r - 1 / r], [r - 1 / r, r + 1 / r]]) / 2
C2 = B2 * B2
q = sp.Matrix([1, 2])
act = lambda L, k_: L * k_ + q - L * q
kk = sp.Matrix([w, 3 * w])
assert (act(B2, act(B2, kk)) - act(C2, kk)).expand() == sp.zeros(2, 1)
Fs = lambda k_: lam * (k_ - q)
assert (Fs(act(B2, kk)) - B2 * Fs(kk)).expand() == sp.zeros(2, 1)
assert sp.Matrix.hstack(Fs(kk), kk).det() != 0  # not proportional to k
# K=0 in D=1: p = m w / k is equivariant
u0 = sp.symbols("u0")
assert sp.simplify(mb * (w - u0 * k1) / k1 - (mb * w / k1 - mb * u0)) == 0
print("PASS R223 F01")

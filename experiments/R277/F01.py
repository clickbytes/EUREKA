"""R277 F01: exact checks of thermal states and lowest energy."""
import sympy as sp

b, w, n, L = sp.symbols("beta omega n L", positive=True)
k = sp.symbols("k", integer=True)

# 1. Bound E >= -ln Z / beta on a finite spectrum, symbolic.
E = [sp.Integer(-7), sp.Integer(0), sp.Rational(5, 2)]
for bb in (sp.Rational(1, 3), sp.Integer(4)):
    Z = sum(sp.exp(-bb * e) for e in E)
    assert all(sp.N(e + sp.log(Z) / bb, 40) >= 0 for e in E)

# 2. Negative temperature: H = -w N is summable for beta < 0 (ratio < 1), not for beta > 0.
ratio = lambda beta: sp.exp(beta * w * 1)          # e^{-beta(-w)}
assert ratio(-1).subs(w, 2) < 1 and ratio(1).subs(w, 2) > 1

# 3. GEN: K = n1+n2 commutes with H = n1-n2; the K-state is not passive for H.
dim = 3
N = sp.diag(*range(dim)); I = sp.eye(dim)
n1 = sp.kronecker_product(N, I); n2 = sp.kronecker_product(I, N)
H, K = n1 - n2, n1 + n2
assert H * K == K * H
x = sp.Rational(1, 3)
rho = sp.diag(*[x ** K[i, i] for i in range(dim**2)]); rho /= rho.trace()
i, j = 1, 0                                        # |0,1> (energy -1) and |0,0>
U = sp.eye(9); U[i, i] = U[j, j] = 0; U[i, j] = U[j, i] = 1
assert (H * rho - H * U * rho * U.T).trace() > 0   # work is drawn

# 4. Classical countermodel: terms exp(-n^4 + beta n^3) have ratio -> 0; dip centres -> -oo.
logratio = sp.expand(-(n + 1) ** 4 + b * (n + 1) ** 3 + n**4 - b * n**3)
assert sp.limit(logratio, n, sp.oo) == -sp.oo
assert sp.limit(n**2 / 2 - n**3, n, sp.oo) == -sp.oo
# negative control: depth n^3 with width exp(-n^2) does not give a convergent bound
assert sp.limit(-(n**2) + b * n**3, n, sp.oo) == sp.oo

# 5. Product state on two-level sites with energies 0, n: KMS per site; box energies counted from the
# empty state have no floor per volume (from the filled sea they do: see review_independent.py).
eps = sp.symbols("e", real=True)
r = sp.diag(1, sp.exp(-b * eps)) / (1 + sp.exp(-b * eps))
h = sp.diag(0, eps)
A = sp.Matrix(2, 2, sp.symbols("a0:4")); B = sp.Matrix(2, 2, sp.symbols("c0:4"))
tauB = sp.diag(1, sp.exp(-b * eps)) * B * sp.diag(1, sp.exp(b * eps))   # e^{-bH} B e^{bH}
assert sp.simplify((r * A * tauB).trace() - (r * B * A).trace()) == 0
for LL in (3, 10):
    Emin = sum(min(0, m) for m in range(-LL, LL + 1))
    assert Emin == -LL * (LL + 1) // 2
assert sp.limit(-L * (L + 1) / 2 / (2 * L + 1), L, sp.oo) == -sp.oo

# 6. Converse fails: hydrogen terms n^2 exp(beta/n^2) >= n^2.
assert sp.limit(n**2 * sp.exp(b / n**2), n, sp.oo) == sp.oo
print("PASS R277 F01")

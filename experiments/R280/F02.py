"""R280 F02: exact finite checks of the ladder theorem, countermodels and mode factors."""
import sympy as sp


def down_up(r, M):
    """One state per step, a|n> = sqrt(r[n])|n-1>, steps 0..M: (a^+a, a a^+) diagonals."""
    a = sp.zeros(M+1)
    for n in range(1, M+1):
        a[n-1, n] = sp.sqrt(r(n))
    return [(a.T*a)[n, n] for n in range(M+1)], [(a*a.T)[n, n] for n in range(M+1)]


M = 6
up, dn = down_up(lambda n: n, M)
assert all(dn[n] - up[n] == 1 for n in range(M))        # +1 below the cut
assert dn[M] == 0                                        # NTP model: top step does not emit
up, dn = down_up(lambda n: n*n, M)
assert len({dn[n]-up[n] for n in range(M)}) > 1          # ABL broken
h = sp.Rational(1, 4)
wig = lambda n: n if n % 2 == 0 else n - 1 + 2*h
up, dn = down_up(wig, M)
assert up[:5] == [0, sp.Rational(1, 2), 2, sp.Rational(5, 2), 4]
assert all(up[n] + dn[n] == 2*(n+h) for n in range(M))
assert [dn[n]-up[n] for n in range(4)] == [2*h, 2*(1-h)]*2
assert up[1] != (up[0]+up[2])/2                          # same mean energy, different absorption
# STP broken: a = U sqrt(N)
N = sp.diag(0, 1, 2, 3)
U = sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 1, 0, 0]])
a = U*sp.diag(0, 1, sp.sqrt(2), sp.sqrt(3))
assert a.T*a == N and U*U.T == sp.eye(4) and N*a - a*N != -a
assert a*a.T == U*N*U.T
# LOW broken: states v, 0, 1, 2 with v a second lowest state
a = sp.zeros(4)
a[1, 2], a[2, 3] = 1, sp.sqrt(2)
assert a.T*a == sp.diag(0, 0, 1, 2) and (a*a.T)[0, 0] == 0
# Einstein B symmetry from hermiticity
g1, g2 = 3, 5
Mm = sp.Matrix(g2, g1, lambda i, j: sp.Rational(i*i+2*j+1, 7) + sp.I*(i-j))
B12 = sum(abs(Mm[i, j])**2 for i in range(g2) for j in range(g1))/g1
B21 = sum(abs(Mm.H[j, i])**2 for i in range(g2) for j in range(g1))/g2
assert sp.simplify(g1*B12 - g2*B21) == 0
# orientation factor 3
th = sp.symbols("theta")
mean = sp.integrate(sp.cos(th)**2*sp.sin(th), (th, 0, sp.pi))/2
assert mean == sp.Rational(1, 3) and 1/mean == 3
nu, c, hh, al, K, nb, F = sp.symbols("nu c h alpha K nbar F", positive=True)
rho = 8*sp.pi*nu**2/c**3
B = K*al*nb/(rho*hh*nu*nb)
assert sp.simplify(K*al/B - 8*sp.pi*hh*nu**3/c**3) == 0
assert sp.simplify(F*K*al/(F*K*al*nb/(F*rho*hh*nu*nb)) - F*rho*hh*nu) == 0   # cavity factor
# LCP model: two upper sublevels, one mode each; atom basis (g, e1, e2)
K_ = 5
low = sp.zeros(K_)
for n_ in range(1, K_):
    low[n_-1, n_] = sp.sqrt(n_)
one = sp.eye(K_)
a1, a2 = sp.kronecker_product(low, one), sp.kronecker_product(one, low)
ket = lambda i: sp.Matrix([1 if j == i else 0 for j in range(3)])
up_ = sp.kronecker_product(ket(1)*ket(0).T, a1) + sp.kronecker_product(ket(2)*ket(0).T, a2)
V = up_ + up_.T
dim = K_*K_
rate = V.T*V


def block(atom):
    return rate[atom*dim:(atom+1)*dim, atom*dim:(atom+1)*dim]


for i in range(K_-1):
    for j in range(K_-1):
        s_ = i*K_ + j
        assert block(0)[s_, s_] == i+j                       # absorption = N
        assert block(1)[s_, s_] + block(2)[s_, s_] == i+j+2  # g2 (B u + A): A doubles
# within one step absorption is N times the identity (no cross terms)
for i in range(dim):
    for j in range(dim):
        if i//K_ + i % K_ < K_-1 and j//K_ + j % K_ < K_-1 and i != j:
            assert block(0)[i, j] == 0
# negative control: one upper state coupled to a1 + a2 breaks ABL
X = a1 + a2
assert (X.T*X)[1, K_] != 0
# SUB model
M2 = [1, 3]
assert 2*M2[1] != 1*sum(M2)
# UEX model: u' = rho lw (n + 1/2)
B_, A_ = sp.symbols("B_ A_")
ru = sp.symbols("ru", positive=True)
sol = sp.solve(sp.Poly(sp.expand(K*al*nb - (B_*ru*(nb+sp.Rational(1, 2)) - A_)), nb).coeffs(), [B_, A_], dict=True)[0]
assert sp.simplify(sol[A_]/sol[B_] - ru/2) == 0
# half offset needs the quadratic form
h0, lam = sp.symbols("h0 lam", positive=True)
N_ = sp.symbols("N")
form = sp.expand(al*(2*N_+1)/2 - lam*(N_+h0))
assert sp.solve(sp.Poly(form, N_).coeffs(), [al, h0], dict=True) == [{al: lam, h0: sp.Rational(1, 2)}]
print("PASS F02")

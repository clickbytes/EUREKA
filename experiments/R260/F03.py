"""R260 F03 exact checks: charge brackets and the count of vanishing roots."""
import sympy as sp

w, k, s = sp.symbols("omega k s")

def M_of(n, mus):
    M = sp.zeros(n)
    for a, mu in enumerate(mus):
        M[2*a, 2*a + 1], M[2*a + 1, 2*a] = mu, -mu
    return M

def spd(n, seed):
    B = sp.Matrix(n, n, lambda i, j: ((seed + 3*i + 5*j*j + i*j) % 7) - 3)
    return B.T*B + sp.eye(n)

def low(expr, var):
    return min(m[0] for m in sp.Poly(expr, var).monoms())

for n, r in ((2, 0), (2, 1), (3, 1), (4, 1), (4, 2)):
    M = M_of(n, [2, 3][:r])
    g, h = spd(n, 1), spd(n, 4)
    det = sp.expand((-w**2*g + sp.I*w*M + h*k**2).det(method="domain-ge"))
    assert low(det.subs(k, 0), w) == 2*n - 2*r          # n-r branches go to zero
    # linear branches: leading coefficient at w = s k has n-2r root pairs
    for power, pairs in ((1, n - 2*r), (2, r)):
        p = sp.Poly(sp.expand(det.subs(w, s*k**power)), k)
        lead = p.as_expr().coeff(k, min(m[0] for m in p.monoms()))
        q = sp.Poly(lead, s)
        nonzero = q.degree() - min(m[0] for m in q.monoms())
        assert nonzero >= 2*pairs
        if pairs:
            even = sp.Poly(sp.expand(lead/s**min(m[0] for m in q.monoms())), s)
            assert even.degree() == 2*pairs              # exactly these finite roots
# negative control: with M=0 the count is n, not n-1
assert low(sp.expand((-w**2*spd(2, 1)).det()), w) == 4

# charge bracket {Q_a,Q_b} = -M_ab V for Q_a = p_a - M_ab pi^b / 2
pi = sp.symbols("q1 q2"); p = sp.symbols("p1 p2"); mu = sp.Symbol("mu")
M = sp.Matrix([[0, mu], [-mu, 0]])
Q = [p[a] - sum(M[a, b]*pi[b] for b in range(2))/2 for a in range(2)]
pb = lambda F, G: sum(F.diff(pi[e])*G.diff(p[e]) - F.diff(p[e])*G.diff(pi[e]) for e in range(2))
assert sp.simplify(pb(Q[0], Q[1]) + M[0, 1]) == 0

# ferromagnet: one branch, w = +- h k^2/mu
hh, m = sp.symbols("h mu", positive=True)
d = (sp.I*w*M.subs(mu, m) + hh*k**2*sp.eye(2)).det()
assert set(sp.solve(d, w)) == {hh*k**2/m, -hh*k**2/m}
# antiferromagnet: linear spin waves
J, S = sp.symbols("J S", positive=True)
for D in (1, 2, 3):
    ks = sp.symbols(f"k0:{D}")
    gam = sum(sp.cos(q) for q in ks)/D
    om2 = (2*J*S*D)**2*(1 - gam**2)
    lim = sp.limit((om2.subs({q: 0 for q in ks[1:]}).subs(ks[0], k))/k**2, k, 0)
    assert sp.simplify(lim - 4*J**2*S**2*D) == 0

# elastic crystal: D branches
lam, sh, kx, ky, kz = sp.symbols("lambda mu kx ky kz")
for D in (2, 3):
    K = sp.Matrix([kx, ky, kz][:D]); k2 = K.dot(K)
    A = sh*k2*sp.eye(D) + (lam + sh)*K*K.T
    x = sp.Symbol("x")
    assert sp.expand(A.charpoly(x).as_expr() - (x - sh*k2)**(D - 1)*(x - (lam + 2*sh)*k2)) == 0
    assert D < D*(D + 1)//2
print("ok F03")

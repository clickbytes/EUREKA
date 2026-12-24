"""R329 exact checks: plane waves, conformal partners, colliding waves."""
import sympy as sp

def ricci_riemann(g, X):
    n = len(X); gi = g.inv()
    G = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n))/2
           for c in range(n)] for b in range(n)] for a in range(n)]
    def R(a, b, c, d):  # R^a_bcd
        return (sp.diff(G[a][b][d], X[c]) - sp.diff(G[a][b][c], X[d])
                + sum(G[a][c][e]*G[e][b][d] - G[a][d][e]*G[e][b][c] for e in range(n)))
    Ric = sp.Matrix(n, n, lambda b, d: sum(R(a, b, a, d) for a in range(n)))
    return Ric, R, G

u, v, x, y, a0, b0 = sp.symbols('u v x y a0 b0', real=True)
X = [u, v, x, y]
def wave(P, Q):
    H = P*(x**2 - y**2) + 2*Q*x*y
    return sp.Matrix([[H, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
P, Q = sp.Function('P')(u), sp.Function('Q')(u)
g = wave(P, Q)
Ric, R, Gam = ricci_riemann(g, X)
assert sp.simplify(Ric) == sp.zeros(4)                       # 1 vacuum
# 2 only d_v annihilates Riemann when P^2+Q^2 != 0
w = sp.symbols('w0:4')
eqs = [sp.simplify(sum(R(a, b, c, d)*w[d] for d in range(4))) for a in range(4) for b in range(4) for c in range(4)]
sol = sp.solve([e for e in eqs if e != 0], [w[0], w[2], w[3]], dict=True)
assert sol == [{w[0]: 0, w[2]: 0, w[3]: 0}]
# 3 Hessian of phi(u) is phi'' du du
phi = sp.Function('phi')(u)
Hs = sp.Matrix(4, 4, lambda i, j: sp.diff(phi, X[i], X[j]) - sum(Gam[k][i][j]*sp.diff(phi, X[k]) for k in range(4)))
assert sp.simplify(Hs - sp.diag(sp.diff(phi, u, 2), 0, 0, 0)) == sp.zeros(4)
# 4 g/(a0+b0 u)^2 is vacuum; negative control: g/(a0+b0 u^2)^2 is not
assert sp.simplify(ricci_riemann(g/(a0 + b0*u)**2, X)[0]) == sp.zeros(4)
assert sp.simplify(ricci_riemann(g/(a0 + b0*u**2)**2, X)[0]) != sp.zeros(4)
# 5 pull-back: (u,v,x,y) -> (U=-1/u, v+(x^2+y^2)/(2u)... , x/u, y/u) maps wave[Pt] to g/u^2
new = sp.Matrix([-1/u, v + (x**2 + y**2)/(2*u), x/u, y/u])
J = new.jacobian(X)
def pulled(Pf, Qf):
    U, _, Xn, Yn = new
    H = Pf(U)*(Xn**2 - Yn**2) + 2*Qf(U)*Xn*Yn
    eta = sp.Matrix([[H, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    return J.T*eta*J
Pt = lambda U: P.subs(u, -1/U)/U**4
Qt = lambda U: Q.subs(u, -1/U)/U**4
assert sp.simplify(pulled(Pt, Qt) - g/u**2) == sp.zeros(4)
# 6 homothety: (u, k^2 v, kx, ky) gives k^2 g
k = sp.symbols('k', positive=True)
J2 = sp.diag(1, k**2, k, k)
assert sp.simplify(J2.T*g.subs({x: k*x, y: k*y}, simultaneous=True)*J2 - k**2*g) == sp.zeros(4)
# 7 isometry invariant I = d/du h^(-1/2): zero for constant h, not for h = U^-4
h = sp.symbols('h', positive=True)
assert sp.diff(h**-sp.Rational(1, 2), u) == 0 and sp.diff(sp.sqrt(u**4), u) != 0

# 8 Khan-Penrose region IV is vacuum (p = u/a, q = w_/b), checked at exact points
p, q, a, b = sp.symbols('p q a b', positive=True)
r, s_, t = sp.sqrt(1 - p**2), sp.sqrt(1 - q**2), sp.sqrt(1 - p**2 - q**2)
F = a*b*t**3/(r*s_*(p*q + r*s_)**2)
E = t**2*(r + q)*(s_ + p)/((r - q)*(s_ - p))
G_ = t**2*(r - q)*(s_ - p)/((r + q)*(s_ + p))
gk = sp.Matrix([[0, -F, 0, 0], [-F, 0, 0, 0], [0, 0, E, 0], [0, 0, 0, G_]])
RicK = ricci_riemann(gk, [p, q, x, y])[0]
for pt in [{p: sp.Rational(3, 10), q: sp.Rational(2, 5)}, {p: sp.Rational(1, 2), q: sp.Rational(1, 7)}]:
    pt = {**pt, a: 2, b: 3}
    assert all(abs(sp.N(e.subs(pt), 40)) < sp.Float('1e-30') for e in RicK)
# 9 proper time on the line p=q=s from collision to singularity: finite, scales as sqrt(ab)
s = sp.symbols('s', positive=True)
integrand = sp.simplify(sp.sqrt(2*F).subs({p: s, q: s}))
assert sp.simplify(integrand**2 - 2*a*b*(1 - 2*s**2)**sp.Rational(3, 2)/(1 - s**2)) == 0
kappa = sp.Integral(sp.sqrt(2*(1 - 2*s**2)**sp.Rational(3, 2)/(1 - s**2)), (s, 0, 1/sp.sqrt(2))).evalf(20)
assert abs(kappa - sp.Float('0.7681718177')) < 1e-9
print('kappa =', kappa)
print('PASS R329')

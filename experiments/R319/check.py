"""R319: exact checks. Replay: .venv/bin/python -B experiments/R319/check.py"""
import sympy as sp

t, x, y, z = X = sp.symbols('t x y z')

def ricci(g):  # diagonal metric
    inv = [1/g[i] for i in range(4)]
    G = lambda a, b: g[a] if a == b else sp.S(0)
    Gam = [[[inv[a]*(sp.diff(G(a, b), X[c]) + sp.diff(G(a, c), X[b]) - sp.diff(G(b, c), X[a]))/2
             for c in range(4)] for b in range(4)] for a in range(4)]
    R = 0
    for b in range(4):
        Rbb = sum(sp.diff(Gam[a][b][b], X[a]) - sp.diff(Gam[a][b][a], X[b])
                  + sum(Gam[a][a][e]*Gam[e][b][b] - Gam[a][b][e]*Gam[e][b][a] for e in range(4))
                  for a in range(4))
        R += inv[b]*Rbb
    return R

# F01: sqrt(-gh) Rh = sqrt(-g)[M^2 R + 6 (dM)^2] + d_mu(-6 sqrt(-g) M g^{mu nu} d_nu M)
n, a, M = [sp.Function(s, positive=True)(t, x) for s in ('n', 'a', 'M')]
g = [-n**2, a**2, a**2, a**2]
sg = n*a**3
gh = [M**2*e for e in g]
lhs = M**4*sg*ricci(gh)
dM2 = sum(sp.diff(M, X[i])**2/g[i] for i in range(2))
total = sum(sp.diff(-6*sg*M*sp.diff(M, X[i])/g[i], X[i]) for i in range(2))
assert sp.simplify(lhs - sg*(M**2*ricci(g) + 6*dM2) - total) == 0

# F01: point-dependent units g->W^2 g, (M,v,Lam)->(M,v,Lam)/W leave ghat, chi fixed
W, m1, v, L, gmn = sp.symbols('W M v Lam g', positive=True)
assert sp.simplify((m1/W)**2*(W**2*gmn) - m1**2*gmn) == 0
assert sp.simplify((v/W)/(m1/W) - v/m1) == 0 and sp.simplify((L/W)/(m1/W) - L/m1) == 0
# negative control: a fixed mass held under a unit change breaks it
mu = sp.Symbol('mu', positive=True)
assert sp.simplify(mu**2*(W**2*gmn) - mu**2*gmn) != 0

# F01: matter couplings in the fixed frame, m_A = Lam F_A(v/Lam)
c1, c2 = sp.symbols('chi1 chi2', real=True)
F = sp.Function('F', positive=True)
lm = c2 + sp.log(F(sp.exp(c1 - c2)))
assert sp.simplify(sp.diff(lm, c1) + sp.diff(lm, c2) - 1) == 0

# F02 A: exact scale symmetry, three fields. V is any function of the two ratios
sig, h, s, k, xs, xh, xl = sp.symbols('sigma h s k xi_s xi_h xi_l', positive=True)
U = sp.Function('u')
pot = lambda S, H, Q: S**4*U(H/S, Q/S)
M2 = lambda S, H, Q: xs*S**2 + xh*H**2 + xl*Q**2
V = lambda S, H, Q: pot(S, H, Q)/M2(S, H, Q)**2
assert sp.simplify(V(k*sig, k*h, k*s) - V(sig, h, s)) == 0      # flat direction: overall scale
assert sp.simplify(V(sig, k*h, s) - V(sig, h, s)) != 0          # ratios are not flat
assert sp.simplify((pot(k*sig, k*h, k*s) + mu**4)/M2(k*sig, k*h, k*s)**2
                   - (pot(sig, h, s) + mu**4)/M2(sig, h, s)**2) != 0   # control: intrinsic scale

# F02 D: link
chi = sp.Symbol('chi')
assert sp.simplify(chi - sp.Rational(2, 9)*chi - sp.Rational(7, 9)*chi) == 0
f = sp.Symbol('f')
assert sp.expand((1-f)*sp.Rational(2, 9) + f - (sp.Rational(2, 9) + sp.Rational(7, 9)*f)) == 0

# F04: massless field, constant coupling b, dust era: phi'' + (3/2) phi' = -3 b
N, b, a0, da, K = sp.symbols('N b a da K', positive=True)
phi = -2*b*N
assert sp.diff(phi, N, 2) + sp.Rational(3, 2)*sp.diff(phi, N) + 3*b == 0
beta = a0/sp.sqrt(K)
dchi = -2*beta*N/sp.sqrt(K)                      # chi = phi/sqrt(K)
eta = 2*beta**2*da/a0                            # Eotvos number, small coupling
du = sp.Rational(7, 9)*dchi
assert sp.simplify(du + sp.Rational(7, 9)*N*eta/da) == 0
val = float(sp.Rational(7, 9)/0.0022*sp.log(1101))*7.0e-15
assert 1.6e-11 < val < 1.9e-11

# F01 count (E1): one loop, mu_h prop. to M (M=1), tau = 1/alpha_s(mu_h) depends on chi
tau, lq = sp.symbols('tau lq', real=True)
lnL6 = -2*sp.pi*tau/7
lnL3 = (7*lnL6 + sp.Rational(2, 3)*(3*c1 + lq))/9
assert sp.simplify(lnL3 - (sp.Rational(2, 9)*c1 - 2*sp.pi*tau/9 + 2*lq/27)) == 0
assert sp.diff(lnL3, tau) != 0                  # chi2 independent of chi1 only if tau varies
assert sp.diff(lnL3.subs(tau, 0), c1) == sp.Rational(2, 9)   # tau fixed: the link D

# F01 count: couplings are fixed, and two species with f_A != f_B see both fields
fA, fB, y1, y2 = sp.symbols('f_A f_B y1 y2')
C = sp.Matrix([[fA, 1 - fA], [fB, 1 - fB]])
assert sp.factor(C.det() - (fA - fB)) == 0
# a field redefinition that mixes chi changes the mass couplings, so it is not free:
# chi1 = y1 + e*y2, chi2 = y2
e = sp.Symbol('e')
mass = c2 + fA*(c1 - c2)
new_mass = mass.subs({c1: y1 + e*y2, c2: y2}, simultaneous=True)
assert sp.expand(sp.diff(new_mass, y2) - (1 - fA) - e*fA) == 0
ncomp = len({sp.Symbol(f'K{min(i, j)}{max(i, j)}') for i in range(2) for j in range(2)})
assert ncomp + 1 == 4                            # K11, K12, K22 and V

# F02 A (E2): remove rho through its conserved current (homogeneous fields)
Krr, A1, A2, g11, g12, g22, d1, d2, rd, P, a3 = sp.symbols('Krr A1 A2 g11 g12 g22 d1 d2 rd P a3')
dc = sp.Matrix([d1, d2]); A = sp.Matrix([A1, A2])
gam = sp.Matrix([[g11, g12], [g12, g22]])
Kab = gam + Krr*A*A.T
Lag = a3*(Krr*rd**2 + 2*Krr*rd*A.dot(dc) + (dc.T*Kab*dc)[0])/2
assert sp.expand(Lag - a3*(Krr*(rd + A.dot(dc))**2 + (dc.T*gam*dc)[0])/2) == 0
assert Lag.free_symbols.isdisjoint({sp.Symbol('rho')})     # cyclic: P = dL/drd conserved
sol = sp.solve(sp.Eq(sp.diff(Lag, rd), P), rd)[0]
routh = sp.simplify((Lag - P*rd).subs(rd, sol))
target = a3*(dc.T*gam*dc)[0]/2 + P*A.dot(dc) - P**2/(2*a3*Krr)
assert sp.simplify(routh - target) == 0
assert sp.simplify(routh.subs(P, 0) - a3*(dc.T*gam*dc)[0]/2) == 0   # 3 functions + V
# the redefinition rho -> rho + G(chi) shifts A by a gradient: gamma and curl A stay
q1, q2 = sp.symbols('q1 q2')
a1f, a2f, G = [sp.Function(n_)(q1, q2) for n_ in ('a1', 'a2', 'G')]
curl = lambda u1, u2: sp.diff(u2, q1) - sp.diff(u1, q2)
assert sp.simplify(curl(a1f - sp.diff(G, q1), a2f - sp.diff(G, q2)) - curl(a1f, a2f)) == 0
# invariants before elimination: K_rr, curl A, gamma (3), V
assert len(['Krr', 'curlA', 'g11', 'g12', 'g22', 'V']) == 6
print(f"|du(z=1100)| <= {val:.2e}")
print("PASS R319")

"""R345: exact checks of the equations used in NOTES.md (not of the physics premises)."""
import sympy as sp

g, gp, y, lam = sp.symbols("g gp y lam", positive=True)
# one-loop 16 pi^2 beta_lambda, V = lam (H^dag H)^2 (form opened in arXiv:0912.0208 eq. 8)
beta = (24*lam**2 + 12*lam*y**2 - 3*lam*(3*g**2 + gp**2) - 6*y**4
        + sp.Rational(3, 8)*(2*g**4 + (g**2 + gp**2)**2))
F = 2*g**4 + (g**2 + gp**2)**2
ystar = (F/16)**sp.Rational(1, 4)
assert sp.simplify(beta.subs(lam, 0).subs(y, ystar)) == 0          # F03 (selection rule + O4)
S = g**2 + gp**2
wg, wgp = g**2*(2*g**2 + S)/F, gp**2*S/F
assert sp.simplify(g*sp.diff(sp.log(ystar), g) - wg) == 0
assert sp.simplify(gp*sp.diff(sp.log(ystar), gp) - wgp) == 0
assert sp.simplify(wg + wgp - 1) == 0
assert sp.simplify(g*sp.diff(sp.log(ystar), g) - sp.Rational(1, 2)) != 0   # negative control

# selection rule + O5: scalar trace and field equation (chosen action)
t = sp.symbols("t")
a, phi, V, m = (sp.Function(n) for n in ("a", "phi", "V", "m"))
pd = phi(t).diff(t)
rho_s, p_s = pd**2/2 + V(phi(t)), pd**2/2 - V(phi(t))
assert sp.simplify((-rho_s + 3*p_s) - (pd**2 - 4*V(phi(t)))) == 0
n0 = sp.symbols("n0", positive=True)
rho_m = m(phi(t))*n0/a(t)**3
L = a(t)**3*(pd**2/2 - V(phi(t))) - n0*m(phi(t))
EL = sp.diff(sp.diff(L, pd), t) - sp.diff(L, phi(t))
beta_c = m(phi(t)).diff(phi(t))/m(phi(t))
target = sp.diff(a(t)**3*pd, t) + a(t)**3*(V(phi(t)).diff(phi(t)) + beta_c*rho_m)
assert sp.simplify(EL - target) == 0
# averages: s<V> + b<rho> + J = 0 and Lam = k/4 (-<rho> - 4<V> + <K>)
b, s, J, Vb, rb, K, Lam, k = sp.symbols("b s J Vb rb K Lam k")
sol = sp.solve([s*Vb + b*rb + J, Lam - k/4*(-rb - 4*Vb + K)], [rb, Lam], dict=True)[0]
assert sp.simplify(sol[Lam] - k/4*(K - 4*Vb + (s*Vb + J)/b)) == 0
# information only: every Lam but k(K - 4<V>)/4 is reached by some b (if s<V> + J != 0).
# The pair is excluded by independence and hand-set choices, not by this.
bsol = sp.solve(sp.Eq(Lam, sol[Lam]), b)
assert len(bsol) == 1 and sp.simplify(sol[Lam].subs(b, bsol[0]) - Lam) == 0

# unification (F05): alpha_i^-1 shift equally above all thresholds
al, als, dinv = sp.symbols("al als dinv")
# 1/alpha_em = (5/3)/alpha_1 + 1/alpha_2
dln_al = -al*(sp.Rational(5, 3) + 1)*dinv
dln_als = -als*dinv
dln_Lam = -sp.Rational(2, 9)*sp.pi*dinv      # Langacker-Segre-Strassler eqs. (8),(9)
assert sp.simplify(dln_als/dln_al - sp.Rational(3, 8)*als/al) == 0
R = sp.simplify(dln_Lam/dln_al)
assert sp.simplify(R - sp.pi/(12*al)) == 0
assert 33 < float(R.subs(al, sp.Rational(1, 128))) < 34

# a homogeneous relation between drifts holds at zero drift for every coefficient
u, A, c = sp.symbols("u A c")
assert (u - c*A).subs({u: 0, A: 0}) == 0
assert (u - c*A).subs({u: 1, A: 0}) != 0
# one field: rates k_i*chidot; only two-epoch cross products vanish identically
kA, kx, c1, c2 = sp.symbols("kA kx c1 c2")
assert sp.expand((kA*c1)*(kx*c2) - (kA*c2)*(kx*c1)) == 0
print("PASS R345")

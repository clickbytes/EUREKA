"""R322: exact identities behind the heat cards. No simulation."""
import sympy as sp

b, m, p, x, T = sp.symbols('beta m p x T', positive=True)
E0, E1, E2 = sp.symbols('E0 E1 E2', real=True)

# F01. Product law holds for the exponential (the converse: IND is equivalent to it); a power law fails (negative control).
F = lambda E: sp.exp(-b*E)
assert sp.simplify(F(E1)*F(E2) - F(E1+E2)) == 0
G = lambda E: (1+E)**-2
assert sp.simplify((G(1)*G(2)) - (G(0)*G(3))) != 0   # same total, different joint weight

# F01. Gas law: <p.v> = 3kT with measure d^3p; a measure |p|^a d^3p gives (3+a)kT.
w = sp.exp(-b*p**2/(2*m))
def pv(a):
    num = sp.integrate(p**(2+a)*(p**2/m)*w, (p, 0, sp.oo))
    den = sp.integrate(p**(2+a)*w, (p, 0, sp.oo))
    return sp.simplify(sp.gammasimp(num/den))
assert pv(0) == 3/b
assert pv(1) == 4/b            # negative control: other state count, no p = n k T
# relativistic step: d(p^3 e^{-bE})/dp = (3 p^2 - b p^3 dE/dp) e^{-bE}
E = sp.sqrt(p**2+m**2)
assert sp.simplify(sp.diff(p**3*sp.exp(-b*E), p) - (3*p**2 - b*p**2*(p*sp.diff(E, p)))*sp.exp(-b*E)) == 0

# F02. One ladder mode: mean energy/(kT) = x/(e^x - 1); then the integral.
q = sp.exp(-x)
Z = 1/(1-q)
assert sp.simplify(-sp.diff(sp.log(Z), x)*x - x/(sp.exp(x)-1)) == 0
n = sp.symbols('n', integer=True, positive=True)
term = sp.integrate(x**3*sp.exp(-n*x), (x, 0, sp.oo))
assert sp.simplify(term - 6/n**4) == 0
I = 6*sp.zeta(4)
assert sp.simplify(I/sp.pi**2 - sp.pi**2/15) == 0
# control: at most one quantum per mode gives 7/8
If = 6*sp.Rational(7, 8)*sp.zeta(4)          # alternating sum of 6/n^4
assert sp.simplify(sp.summation((-1)**(n+1)*6/n**4, (n, 1, sp.oo)).rewrite(sp.zeta) - If) == 0 \
    or abs(sp.N(sp.summation((-1)**(n+1)*6/n**4, (n, 1, sp.oo)) - If, 30)) < sp.Float('1e-25')
assert sp.simplify(If/I) == sp.Rational(7, 8)

# F03. Two-qubit swap engine: beta_h Q_h + beta_c Q_c = -(relative entropies).
bh, bc, eh, ec = sp.symbols('b_h b_c e_h e_c', positive=True)
ph, pc = 1/(1+sp.exp(bh*eh)), 1/(1+sp.exp(bc*ec))
Qh, Qc = eh*(ph-pc), ec*(pc-ph)               # energies lost by the baths
lo = lambda a, e: -a*e                        # ln(p/(1-p))
D = (ph-pc)*(lo(bh, eh)-lo(bc, ec))           # D(pc||ph)+D(ph||pc)
assert sp.simplify(bh*Qh + bc*Qc + D) == 0
assert sp.simplify((Qh+Qc)/Qh - (1-ec/eh)) == 0
# negative control: correlated start, thermal marginals, unitary, equal gaps:
# the hotter qubit gains energy with no work.
R = sp.Rational
a, c = R(1, 3), R(1, 4)                       # excited: hot 1/3, cold 1/4
al = R(1, 6)
rho = sp.diag((1-a)*(1-c), (1-a)*c, a*(1-c), a*c)   # |hot,cold>
rho[1, 2], rho[2, 1] = al, al
assert all(v > 0 for v in rho.eigenvals())
U = sp.eye(4)
U[1, 1] = U[2, 2] = R(4, 5); U[1, 2], U[2, 1] = -R(3, 5), R(3, 5)
assert U*U.H == sp.eye(4)
gain = []
for s in (U, U.H):
    r = s*rho*s.H
    gain.append(sp.simplify(r[2, 2]+r[3, 3]-a))
    assert sp.simplify(sum(r[i, i]*k for i, k in enumerate((0, 1, 1, 2))) - (a+c)) == 0
assert max(gain) > 0

# F04. dS = beta*(dU - sum P dE) for any change of a canonical state.
t = sp.symbols('t')
Es = [sp.Function(f'E{i}')(t) for i in range(3)]
B = sp.Function('B')(t)
Zc = sum(sp.exp(-B*e) for e in Es)
P = [sp.exp(-B*e)/Zc for e in Es]
S = B*sum(Pi*e for Pi, e in zip(P, Es)) + sp.log(Zc)   # = -sum P ln P
Uu = sum(Pi*e for Pi, e in zip(P, Es))
heat = sp.diff(Uu, t) - sum(Pi*sp.diff(e, t) for Pi, e in zip(P, Es))
assert sp.simplify(sp.diff(S, t) - B*heat) == 0
# Sackur-Tetrode from Z = (V/lambda^3)^N/N!, Stirling ln N! = N ln N - N
N, V, c0 = sp.symbols('N V c0', positive=True)
lnZ1 = sp.log(V*c0*T**R(3, 2))
def ent(lnZ):
    return lnZ + T*sp.diff(lnZ, T)
Sx = ent(N*lnZ1 - (N*sp.log(N)-N))
assert sp.simplify(sp.expand_log(Sx - N*(sp.log(V*c0*T**R(3, 2)/N) + R(5, 2)), force=True)) == 0
ext = lambda f: sp.simplify(sp.expand_log(f.subs({N: 2*N, V: 2*V}, simultaneous=True) - 2*f, force=True))
assert ext(Sx) == 0
assert sp.simplify(ext(ent(N*lnZ1)) - 2*N*sp.log(2)) == 0   # negative control: no N!
print("PASS R322")

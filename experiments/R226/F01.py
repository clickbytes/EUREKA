"""F01: invariant tensors, total derivatives and the energy of the three-parameter family."""
import itertools
import sympy as sp
from common import ETA, X, check, zero


def invariant_dimension(rank):
    """Dimension of the space of SO+(1,3)-invariant tensors with all indices up."""
    gens = []
    for a, b in itertools.combinations(range(4), 2):
        M = sp.zeros(4)
        M[a, b] = ETA[b, b]
        M[b, a] = -ETA[a, a]
        gens.append(M)
    idx = list(itertools.product(range(4), repeat=rank))
    pos = {t: n for n, t in enumerate(idx)}
    rows = []
    for M in gens:
        nz = {m: [(n, M[m, n]) for n in range(4) if M[m, n] != 0] for m in range(4)}
        for t in idx:
            row = {}
            for slot in range(rank):
                for n, v in nz[t[slot]]:
                    s = t[:slot] + (n,) + t[slot + 1:]
                    row[pos[s]] = row.get(pos[s], 0) + int(v)
            row = {k: v for k, v in row.items() if v}
            if row:
                rows.append(row)
    from sympy.polys.matrices import DomainMatrix
    mat = [[sp.QQ(r.get(j, 0)) for j in range(len(idx))] for r in rows]
    M = DomainMatrix(mat, (len(mat), len(idx)), sp.QQ).to_sparse()
    return len(idx) - M.rank()


check(invariant_dimension(2) == 1, "rank 2")
check(invariant_dimension(3) == 0, "rank 3")
check(invariant_dimension(4) == 4, "rank 4: three metric pairings and epsilon")

# Euler-Lagrange operator for Lagrangians with first derivatives.
A = [sp.Function(f"A{m}")(*X) for m in range(4)]
eta = ETA
dA = [[sp.diff(A[n], X[m]) for n in range(4)] for m in range(4)]


def EL(L):
    out = []
    for n in range(4):
        e = sp.diff(L, A[n])
        for m in range(4):
            e -= sp.diff(sp.diff(L, dA[m][n]), X[m])
        out.append(sp.expand(e.doit()))
    return out


r = range(4)
I1 = sum(eta[m, m] * eta[n, n] * dA[m][n] ** 2 for m in r for n in r)
I2 = sum(eta[m, m] * eta[n, n] * dA[m][n] * dA[n][m] for m in r for n in r)
div = sum(eta[m, m] * dA[m][m] for m in r)
I3 = div ** 2
I4 = sum(sp.LeviCivita(a, b, c, d) * dA[a][b] * dA[c][d]
         for a, b, c, d in itertools.permutations(r))
I5 = sum(eta[m, m] * A[m] ** 2 for m in r)
check(all(zero(e) for e in EL(I2 - I3)), "I2-I3 is a divergence")
check(all(zero(e) for e in EL(I4)), "epsilon term is a divergence")
# Negative control: I1-I3 is not a divergence.
check(not all(zero(e) for e in EL(I1 - I3)), "I1-I3 must have equations")
# Independence of I1, I3, I5.
a, b, d = sp.symbols("a b d")
eqs = EL(a * I1 + b * I3 + d * I5)
coeffs = set()
for e in eqs:
    jets = e.atoms(sp.Derivative) | set(A)
    reps = {j: sp.Dummy() for j in sorted(jets, key=sp.default_sort_key)}
    coeffs |= set(sp.Poly(e.xreplace(reps), *reps.values()).coeffs())
check(sp.solve(list(coeffs), [a, b, d], dict=True) == [{a: 0, b: 0, d: 0}], "independent")

# F^2 form: -F^2/4 = -(I1-I2)/2.
F2 = sum(eta[m, m] * eta[n, n] * (dA[m][n] - dA[n][m]) ** 2 for m in r for n in r)
check(zero(F2 - 2 * (I1 - I2)), "F^2 identity")

# Legendre transform for alpha, beta nonzero. A^mu=(phi,a); E=-grad(phi)-dt a.
al, be, ga, phi = sp.symbols("alpha beta gamma phi")
av = sp.Matrix(sp.symbols("a1:4"))
adot = sp.Matrix(sp.symbols("ad1:4"))
gphi = sp.Matrix(sp.symbols("g1:4"))
phidot, diva, B2 = sp.symbols("phidot diva B2")
E = -gphi - adot
L = al / 2 * (E.dot(E) - B2) - be / 2 * (phidot + diva) ** 2 + ga / 2 * (phi ** 2 - av.dot(av))
pa = sp.Matrix(sp.symbols("p1:4"))
pf = sp.symbols("pf")
sol = sp.solve([sp.diff(L, v) - p for v, p in zip(list(adot) + [phidot], list(pa) + [pf])],
               list(adot) + [phidot], dict=True)[0]
H = sp.expand((pa.dot(adot) + pf * phidot - L).subs(sol))
target = (pa.dot(pa) / (2 * al) - pf ** 2 / (2 * be) - pa.dot(gphi) - pf * diva
          + al * B2 / 2 - ga * phi ** 2 / 2 + ga * av.dot(av) / 2)
check(zero(H - target), "Hamiltonian")

# alpha=0: reduced energy after eliminating a = -grad(pi)/gamma.
gp = sp.Matrix(sp.symbols("q1:4"))
# -pf*div(a) is +a.grad(pf) after integration by parts.
H0 = -pf ** 2 / (2 * be) + av.dot(gp) - ga * phi ** 2 / 2 + ga * av.dot(av) / 2
st = sp.solve([sp.diff(H0, v) for v in av], list(av), dict=True)[0]
Hred = sp.expand(H0.subs(st))
check(zero(Hred - (-pf ** 2 / (2 * be) - gp.dot(gp) / (2 * ga) - ga * phi ** 2 / 2)), "reduced")
good = Hred.subs({be: -1, ga: -1})
check(all(c > 0 for c in sp.Poly(good, pf, phi, *gp).coeffs()), "beta,gamma<0 is positive")
# Negative control: any other sign choice has a negative direction.
for bs, gs in [(1, 1), (1, -1), (-1, 1)]:
    bad = Hred.subs({be: bs, ga: gs})
    check(any(c < 0 for c in sp.Poly(bad, pf, phi, *gp).coeffs()), "negative direction")

# alpha, beta != 0: one negative direction in every sign case.
s = sp.symbols("s", positive=True)
base = {al: 1, B2: 0, diva: 0, phi: 0, pf: 0, **{v: 0 for v in [*pa, *av, *gphi]}}


def val(extra, beta, gamma):
    sub = dict(base)
    sub.update(extra)
    sub[be], sub[ga] = beta, gamma
    return target.subs(sub, simultaneous=True)


check(sp.limit(val({pf: s}, 1, 0), s, sp.oo) == -sp.oo, "beta>0")
check(sp.limit(val({phi: s}, -1, 1), s, sp.oo) == -sp.oo, "gamma>0")
check(sp.limit(val({av[0]: s}, -1, -1), s, sp.oo) == -sp.oo, "gamma<0")
# gamma=0: -pa.grad(phi) = +phi div(pa) is linear in phi.
check(sp.limit(val({pa[0]: 1, gphi[0]: s}, -1, 0), s, sp.oo) == -sp.oo, "gamma=0")
print("F01 ok")

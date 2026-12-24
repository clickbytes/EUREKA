"""R241 F02: exclusion from antisymmetry; parafermion mode; hidden label; two anyons."""
import itertools
import sympy as sp

def constraints(d, N, vectors):
    basis = list(itertools.product(range(d), repeat=N))
    idx = {b: i for i, b in enumerate(basis)}
    rows = []
    for i, j in itertools.combinations(range(N), 2):
        others = [m for m in range(N) if m not in (i, j)]
        for f in vectors:
            for rest in itertools.product(range(d), repeat=len(others)):
                row = [0]*len(basis)
                for p, q in itertools.product(range(d), repeat=2):
                    b = [None]*N
                    b[i], b[j] = p, q
                    for m, r in zip(others, rest):
                        b[m] = r
                    row[idx[tuple(b)]] = f[p]*f[q]
                rows.append(row)
    return sp.Matrix(rows)

for d in (3, 4):
    e = [[int(i == a) for i in range(d)] for a in range(d)]
    sums = [[e[a][i] + e[b][i] for i in range(d)] for a in range(d) for b in range(a+1, d)]
    full = constraints(d, 3, e + sums)
    assert d**3 - full.rank() == sp.binomial(d, 3)          # only Lambda^3 survives
    assert d**3 - constraints(d, 3, e).rank() > sp.binomial(d, 3)  # control: one basis is not enough

# One parafermion mode of order p: a+ = J+, a = J-, spin p/2.
for p in (1, 2, 3, 4):
    Jp = sp.zeros(p+1)
    for n in range(p):
        Jp[n+1, n] = sp.sqrt((n+1)*(p-n))
    Jm = Jp.T
    com = lambda A, B: A*B - B*A
    assert com(com(Jp, Jm), Jm) == -2*Jm                    # Green's trilinear relation
    vac = sp.Matrix([1] + [0]*p)
    assert Jm*vac == sp.zeros(p+1, 1) and Jm*Jp*vac == p*vac
    assert (Jp**p*vac) != sp.zeros(p+1, 1)
    assert (Jp**(p+1)*vac) == sp.zeros(p+1, 1)

# Fermions with a two-valued label: at most two in one spatial mode f.
def antisym(vecs):
    out = {}
    for perm in itertools.permutations(range(len(vecs))):
        inv = sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i+1, len(perm)))
        key = tuple(vecs[i] for i in perm)
        out[key] = out.get(key, 0) + (-1)**inv
    return {k: v for k, v in out.items() if v}
assert antisym([('f', 1), ('f', 2)])
for third in (1, 2):
    assert not antisym([('f', 1), ('f', 2), ('f', third)])

# Two anyons in a harmonic trap, relative coordinate, hbar=1, mass mu.
r, mu, w = sp.symbols('r mu omega', positive=True)
al = sp.symbols('alpha', real=True)
for power, energy in ((al, w*(al+1)), (-al, w*(1-al))):
    R = r**power*sp.exp(-mu*w*r**2/2)
    HR = -(sp.diff(R, r, 2) + sp.diff(R, r)/r - al**2*R/r**2)/(2*mu) + mu*w**2*r**2*R/2
    assert sp.simplify(HR/R - energy) == 0
# control: a wrong power does not solve
R = r**(al+1)*sp.exp(-mu*w*r**2/2)
HR = -(sp.diff(R, r, 2) + sp.diff(R, r)/r - al**2*R/r**2)/(2*mu) + mu*w**2*r**2*R/2
assert sp.diff(sp.simplify(HR/R), r) != 0
print('PASS F02')

"""R241 F04: Galilean fields and particles with either statistics at any spin."""
import itertools
import sympy as sp

I = sp.I
x, t, v, mu = sp.symbols('x t v mu', real=True)
chi = sp.Function('chi')
# boost covariance of i d_t chi = -d_x^2 chi/(2 mu) (one axis; the others are identical)
X = x - v*t
new = sp.exp(I*mu*(v*x - v**2*t/2))*chi(X, t)
res = I*sp.diff(new, t) + sp.diff(new, x, 2)/(2*mu)
u, s = sp.symbols('u s')
res = res.doit()
# replace time derivative by the old equation
old_t = sp.Derivative(chi(u, s), s)
expr = sp.expand(res*sp.exp(-I*mu*(v*x - v**2*t/2)))
expr = expr.subs(x, u + v*t).subs(t, s).doit()
expr = sp.simplify(expr.subs(sp.Derivative(chi(u, s), s), I*sp.diff(chi(u, s), u, 2)/(2*mu)))
assert expr == 0

# Two particles, two sites, spin s: both exchange signs are invariant sectors.
def sector(spin2, sgn):
    n = spin2 + 1
    d = 2*n
    P = sp.zeros(d*d)
    for i, j in itertools.product(range(d), repeat=2):
        P[j*d+i, i*d+j] = 1
    hop = sp.Matrix([[1, -1], [-1, 1]])               # lattice -laplacian, >= 0
    h = sp.Matrix(sp.kronecker_product(hop, sp.eye(n)))
    H = sp.Matrix(sp.kronecker_product(h, sp.eye(d))) + sp.Matrix(sp.kronecker_product(sp.eye(d), h))
    j = sp.Rational(spin2, 2)
    Jp = sp.zeros(n)
    for k in range(1, n):
        m = j - k
        Jp[k-1, k] = sp.sqrt(j*(j+1) - m*(m+1))
    Jz = sp.diag(*[j - k for k in range(n)])
    gens = []
    for J in (Jp, Jp.T, Jz):
        one = sp.Matrix(sp.kronecker_product(sp.eye(2), J))
        gens.append(sp.Matrix(sp.kronecker_product(one, sp.eye(d))) + sp.Matrix(sp.kronecker_product(sp.eye(d), one)))
    Pi = (sp.eye(d*d) + sgn*P)/2
    for O in [H] + gens:
        assert O*Pi == Pi*O
    assert Pi.trace() == d*(d + sgn)//2 > 0
for spin2 in (0, 1, 2):
    for sgn in (1, -1):
        sector(spin2, sgn)

# Equal times, two sites, spin 0 with anticommutators: densities at different sites commute.
a = sp.Matrix([[0, 1], [0, 0]]); Zs = sp.diag(1, -1)
c1 = sp.Matrix(sp.kronecker_product(a, sp.eye(2))); c2 = sp.Matrix(sp.kronecker_product(Zs, a))
assert c1*c2.H + c2.H*c1 == sp.zeros(4) and c1*c1.H + c1.H*c1 == sp.eye(4)
n1, n2 = c1.H*c1, c2.H*c2
assert n1*n2 == n2*n1
assert c1*c2.H - c2.H*c1 != sp.zeros(4)      # control: the field itself is not commuting

# Exchange as a rotation in Schwinger oscillators: a1->a2, a2->-a1, same for b.
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2')
for spin2 in (0, 1, 2, 3):
    for k in range(spin2+1):
        for l in range(spin2+1):
            state = a1**k*b1**(spin2-k)*a2**l*b2**(spin2-l)
            rot = state.subs({a1: a2, a2: -a1, b1: b2, b2: -b1}, simultaneous=True)
            swapped = a1**l*b1**(spin2-l)*a2**k*b2**(spin2-k)
            assert sp.expand(rot - (-1)**spin2*swapped) == 0
# Spin 0 with a transported basis |n> = n in C^3: smooth, normalised, flat, parallel, odd.
th, ph = sp.symbols('theta phi', real=True)
n = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
assert sp.simplify(n.dot(n) - 1) == 0
for q in (th, ph):
    assert sp.simplify(n.dot(n.diff(q))) == 0                      # parallel transport, real so flat
anti_n = n.subs({th: sp.pi - th, ph: ph + sp.pi}, simultaneous=True)
assert (anti_n + n).applyfunc(sp.simplify) == sp.zeros(3, 1)       # exchange sign -1 at spin 0
# control: the quadrupole basis n x n in C^9 is also transported, but even
q2 = sp.Matrix(sp.kronecker_product(n, n))
assert (q2.subs({th: sp.pi - th, ph: ph + sp.pi}, simultaneous=True) - q2).applyfunc(sp.simplify) == sp.zeros(9, 1)
assert all(sp.simplify(q2.dot(q2.diff(x_))) == 0 for x_ in (th, ph))
print('PASS F04')

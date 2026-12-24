"""F02: charge of the condensate and flux periodicity. Exact checks."""
from itertools import product
from math import gcd
from fractions import Fraction
from sympy import Matrix, diff, symbols, sqrt, cos, pi, simplify, Rational, zeros, exp, I, expand, solve

N = 4


def annih(j):
    """Jordan-Wigner annihilator on 4 modes, integer matrix."""
    dim = 2**N
    M = zeros(dim, dim)
    for s in range(dim):
        bits = [(s >> i) & 1 for i in range(N)]
        if bits[j]:
            M[s ^ (1 << j), s] = (-1)**sum(bits[:j])
    return M


c = [annih(j) for j in range(N)]
for i, j in product(range(N), repeat=2):
    assert c[i]*c[j] + c[j]*c[i] == zeros(16, 16)
    assert c[i]*c[j].T + c[j].T*c[i] == (Matrix.eye(16) if i == j else zeros(16, 16))
v = zeros(16, 1); v[0] = v[15] = 1          # norm^2 = 2
ev = lambda O: (v.T*O*v)[0]/2
for i in range(N):
    assert ev(c[i]) == 0
    for j in range(N):
        assert ev(c[i]*c[j]) == 0
        for l in range(N):
            assert ev(c[i]*c[j]*c[l]) == 0
Q = c[0]*c[1]*c[2]*c[3]
assert abs(ev(Q)) == Rational(1, 2)
H = -(Q + Q.T)
assert H*v in (v, -v) and H.rank() == 2     # spectrum -1, 0 (x14), +1
w = zeros(16, 1); w[0] = 1; w[15] = -1
gs = v if H*v == -v else w
assert H*gs == -gs and abs((gs.T*Q*gs)[0]/2) == Rational(1, 2)
# parity superselection dropped: one mode
m = Matrix([1, 1]); cm = Matrix([[0, 1], [0, 0]])
assert (m.T*cm*m)[0]/2 == Rational(1, 2)

# two condensates
def flux(r, qs, ns):                        # in units of h/e
    return Fraction(sum(a*b*m for a, b, m in zip(r, qs, ns)), sum(a*b*b for a, b in zip(r, qs)))


assert flux((1, 2), (2, 2), (1, 0)) == Fraction(1, 6)
for q1, q2 in [(2, 4), (4, 6), (2, 2)]:
    g = gcd(q1, q2); a, b = q1//g, q2//g
    for s in range(-3, 4):
        F = flux((3, 7), (q1, q2), (a*s, b*s))
        assert F == Fraction(s, g) and a*s - q1*F == 0 and b*s - q2*F == 0
assert gcd(4, 6) == 2

# four-site BdG ring, t=1, real-space 8x8 matrix against the closed energies
D, E = symbols('Delta E', positive=True)


def hop(f):
    h = zeros(4, 4)
    ph = {0: 1, Rational(1, 2): (1 + I)/sqrt(2)}[f]     # exp(2 pi i f/4)
    for j in range(4):
        h[(j + 1) % 4, j] += -ph
        h[j, (j + 1) % 4] += -ph.conjugate()
    return h


def bdg_charpoly(f, M):
    h = hop(f)
    dm = Matrix.diag(*[D*I**(M*j) for j in range(4)])
    B = zeros(8, 8)
    B[:4, :4] = h; B[4:, 4:] = -h.conjugate(); B[:4, 4:] = dm; B[4:, :4] = dm.conjugate()
    return B, h


def moments_match(f, M, spectrum):
    """traces of even powers fix the multiset of |eigenvalues| (8 levels)."""
    B, h = bdg_charpoly(f, M)
    P = Matrix.eye(8); B2 = (B*B).expand()
    for p in range(1, 9):
        P = (P*B2).expand()
        assert simplify(expand(P.trace() - sum(e**(2*p) for e in spectrum))) == 0, (f, M, p)


s2, s1, s4 = sqrt(2 + D**2), sqrt(1 + D**2), sqrt(4 + D**2)
# positive quasiparticle energies (each twice: E and -E)
moments_match(Rational(1, 2), 1, [s2]*8)
moments_match(0, 0, [s4]*4 + [D]*4)
moments_match(0, 1, [s1 + 1]*2 + [s1 - 1]*2 + [s1 + 1]*2 + [s1 - 1]*2)
moments_match(0, 2, [2 + D]*2 + [D - 2]*2 + [D]*4)
# many-body ground energy = -(sum of |quasiparticle energies|)/2 here (trace h = 0)
E_half = -4*s2
assert -(8*s2)/2 == E_half
assert simplify(-(4*s4 + 4*D)/2 - (-2*s4 - 2*D)) == 0
assert simplify(-(4*(s1 + 1) + 4*(s1 - 1))/2 + 4*s1) == 0
# strict inequalities for all Delta>=0, by squares
assert expand(16*(2 + D**2) - 4*(s4 + D)**2) == expand(16 + 8*D**2 - 8*D*s4)
assert expand((16 + 8*D**2)**2 - (8*D*s4)**2) == 256          # so difference > 0
assert expand(16*(2 + D**2) - (4 + 2*D)**2) == 12*D**2 - 16*D + 16
assert (-16)**2 - 4*12*16 < 0                                  # positive for all D
assert expand(16*(2 + D**2) - 16*D**2) == 32                   # M=2, D>=2
assert expand(16*(2 + D**2) - 16*(1 + D**2)) == 16             # M=1
# free many-body energies and the Weyl window
lv = lambda f: [-2*cos(pi*m/2 - pi*f/2) for m in range(4)]
ground = lambda f: 2*sum(e for e in lv(f) if e.is_negative)
assert ground(0) == -4 and simplify(ground(Rational(1, 2)) + 4*sqrt(2)) == 0
assert simplify((ground(0) - ground(Rational(1, 2))) - 2*(2*(sqrt(2) - 1))) == 0
# Hubbard perturbation norm: 4 sites, each factor +-1/2
assert max(abs(sum(Fraction(x*y, 4) for x, y in zip(a, b)))
           for a in product((1, -1), repeat=4) for b in product((1, -1), repeat=4)) == 1
# normal ring: odd and even parabolas, mean of E/N has period 1/2
f = symbols('f')
for M in (1, 2, 5):
    odd = sum((n - f)**2 for n in range(-M, M + 1))
    even = sum((n - f)**2 for n in range(-M + 1, M + 1))
    assert expand(odd - (2*M + 1)*f**2).free_symbols == set()
    assert expand(even - 2*M*(f - Rational(1, 2))**2).free_symbols == set()
    o = lambda x: (x - round(x))**2
    e = lambda x: (x - (x.numerator//x.denominator) - Fraction(1, 2))**2
    for x in [Fraction(k, 17) for k in range(17)]:
        assert o(x) + e(x) == o(x + Fraction(1, 2)) + e(x + Fraction(1, 2))
    assert o(Fraction(0)) != o(Fraction(1, 2))                 # each ring alone: no
# condensate at both fluxes needs |U| > 2 sqrt 2
X, Ua = symbols('X U', positive=True)
slope = diff(-4*sqrt(2 + X) + 4*X/Ua, X).subs(X, 0)
assert simplify(slope - (4/Ua - sqrt(2))) == 0 and slope.subs(Ua, 2) > 0 and slope.subs(Ua, 3) < 0
assert simplify(2*sqrt(2) - 2*(sqrt(2) - 1)) == 2          # the two windows do not overlap
# mismatched windings of two condensates: energy falls as 1/R
r1, r2, n1, n2, Rr, z = symbols('r1 r2 n1 n2 R z')
zs = solve(r1*(n1/Rr - z) + r2*(n2/Rr - z), z)[0]
W = 2*pi*Rr*(r1*(n1/Rr - zs)**2 + r2*(n2/Rr - zs)**2)/2
assert simplify(W - pi*r1*r2*(n1 - n2)**2/((r1 + r2)*Rr)) == 0
# gap at general flux
uu, dd, mm, DD, yy = symbols('u delta mu Delta y')
p = (yy - mm + dd**2)**2 + DD**2 - 4*yy*dd**2
assert expand(p.subs(yy, mm + dd**2) - (DD**2 - 4*dd**2*mm)) == 0
assert expand(((uu - dd)**2 + (uu + dd)**2)/2 - mm - (uu**2 - (mm - dd**2))) == 0
# mean energies over parity keep an h/e part
for M in (1, 2, 7):
    tot = lambda x: (2*M + 1)*x**2 + 2*M*(x - Rational(1, 2))**2
    assert tot(Rational(1, 2)) - tot(0) == Rational(1, 4)
print('F02 PASS')

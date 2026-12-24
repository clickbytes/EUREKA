"""R276/F01 exact checks: slow frames."""
import sympy as sp

V, W = sp.symbols('V W')
half = sp.Rational(1, 2)

def E(bodies, V):  # bodies: (m, U, v)
    return sum(m*(v-V)**2*half + U for m, U, v in bodies)

# expansion (2)
m, v, U = sp.symbols('m v U')
assert sp.expand(E([(m, U, v)], V) - (m*v**2/2+U - V*m*v + V**2*m/2)) == 0

# rank: d+2 frames suffice, d+1 do not; d=1..4
for d in range(1, 5):
    e = [[int(i == j) for j in range(d)] for i in range(d)]
    frames = [[0]*d, e[0], [-x for x in e[0]]] + e[1:]
    rows = sp.Matrix([[1] + [-x for x in f] + [sp.Rational(sum(x*x for x in f), 2)] for f in frames])
    assert rows.rank() == d+2
    assert rows[:-1, :].rank() == d+1

# d+1 frame witness
a = [(2, sp.Rational(1, 12), 0)]
b = [(sp.Rational(3, 2), 0, 0), (sp.Rational(3, 2), 0, sp.Rational(1, 3))]
assert E(a, 0) == E(b, 0) and E(a, 1) == E(b, 1)
assert sum(x[0]*x[2] for x in b) - sum(x[0]*x[2] for x in a) == half
assert E(a, 2) != E(b, 2)  # negative control: third frame sees it

# theorem, d=2: odd derivatives of |v|^(2n) give linear forms spanning both components
x, y = sp.symbols('x y')
for n in (1, 2, 3):
    f = (x**2+y**2)**n
    forms = []
    for i in range(2*n):
        D = f
        for var in [x]*i + [y]*(2*n-1-i):
            D = sp.diff(D, var)
        forms.append([D.coeff(x), D.coeff(y)])
        assert sp.expand(D - D.coeff(x)*x - D.coeff(y)*y) == 0
    assert sp.Matrix(forms).rank() == 2

# countermodels
S = lambda f, ins, outs: sp.simplify(sp.expand_trig(sum(f(*o) for o in outs) - sum(f(*i) for i in ins)))
pi = sp.pi
assert S(lambda u: 1-sp.cos(u-V), [(0,), (pi,)], [(pi/2,), (-pi/2,)]) == 0
assert (pi/2 - pi/2) != (0 + pi)
g = lambda u, w: 2-sp.cos(u-V)-sp.cos(w-W)
assert S(g, [(0, 0), (pi, pi)], [(pi/2, pi/2), (-pi/2, -pi/2)]) == 0
# negative control: quadratic energy rejects the same velocities
assert sp.expand(S(lambda u: (u-V)**2/2, [(0,), (pi,)], [(pi/2,), (-pi/2,)])) != 0
# reflection law: energy holds in S only
r = sp.expand(E([(1, 0, -1), (1, 0, 0)], V) - E([(1, 0, 1), (1, 0, 0)], V))
assert r == 2*V
# stored energy breaks SEP and keeps EAF
u = sp.symbols('u')
assert sp.expand(E([(1, 0, u), (1, 0, 0)], V) - (E([(1, 0, 0), (1, 0, 0)], V) + u**2/2 - V*u)) == 0
# unlisted body
assert E([(1, 0, 1), (1, 0, 0), (1, 0, 0)], V) == E([(1, 0, 0), (1, 0, 0), (1, 0, 1)], V)
# REL-invariant law v1 -> 2 v2 - v1 breaks energy and momentum
u1, u2 = sp.symbols('u1 u2')
dK = sp.expand(E([(1, 0, 2*u2-u1), (1, 0, u2)], V) - E([(1, 0, u1), (1, 0, u2)], V))
dp = 2*u2 - 2*u1
assert sp.expand(dK - dp*(u2 - V)) == 0 and dp != 0
print('PASS F01')

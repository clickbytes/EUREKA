"""R220 F05: countermodels. W2 solves the full second-order equations."""
import sympy as sp

t = sp.symbols('t')
vx, vy, ax, ay, A = sp.symbols('vx vy ax ay A')
g2 = 1 / (1 - vx**2 - vy**2)
alpha2 = g2**2 * (ax**2 + ay**2) + g2**3 * (vx * ax + vy * ay)**2
L = -A * sp.sqrt(1 - vx**2 - vy**2) * (1 + alpha2)

def solve_circle(r, om):
    x, y = r * sp.cos(om * t), r * sp.sin(om * t)
    sub = {vx: x.diff(t), vy: y.diff(t), ax: x.diff(t, 2), ay: y.diff(t, 2)}
    out_P, H = [], 0
    for q, a in ((vx, ax), (vy, ay)):
        pa = sp.diff(L, a).subs(sub, simultaneous=True)
        pv = sp.diff(L, q).subs(sub, simultaneous=True)
        P = pv - pa.diff(t)
        out_P.append(P)
        H += P * sub[q] + pa * sub[a]
    H -= L.subs(sub, simultaneous=True)
    return out_P, H

def at(expr, value):
    return sp.nsimplify(0) if expr == 0 else sp.simplify(sp.trigsimp(expr.subs(t, value)))

P, H = solve_circle(sp.Integer(1), sp.Rational(1, 2))
times = (0, sp.pi / 3, sp.pi, 2 * sp.pi)
# dP/dt = 0 (Euler-Lagrange) and in fact P = 0
for comp in P:
    s = sp.trigsimp(sp.simplify(comp))
    assert s == 0, s
H = sp.simplify(sp.trigsimp(H))
assert all(sp.simplify(at(H, v) - 4 * A / (3 * sp.sqrt(3))) == 0 for v in times)
assert sp.simplify(4 / (3 * sp.sqrt(3)) - 1) != 0
# negative control: another radius is not a solution
Pbad, _ = solve_circle(sp.Integer(2), sp.Rational(1, 4))
assert any(at(c, sp.pi / 3) != 0 for c in Pbad)

# W3: log-cosh Lagrangian and E0 = a m c^2 (c = 1)
b, U, a, p = sp.symbols('b U a p', positive=True)
Lc = U / a * (b * sp.atanh(b) + sp.log(1 - b**2) / 2) - U
assert sp.simplify(sp.diff(Lc, b) - U / a * sp.atanh(b)) == 0
mass = sp.diff(Lc, b, 2).subs(b, 0)
E0 = -Lc.subs(b, 0)
assert mass == U / a and E0 == U and sp.simplify(E0 - a * mass) == 0
H3 = U * (1 + sp.log(sp.cosh(a * p / U)) / a)
assert sp.simplify(sp.diff(H3, p) - sp.tanh(a * p / U)) == 0

# W4: conservation in one frame only (K = 1)
before_E, after_E = 3 - 0, 2 * (2 * 1 - sp.Rational(1, 2))
assert before_E == after_E
Q, dm = 2 * (2 - 1) * 1, 2 * 1 - 3
assert Q == 2 and -dm == 1
gu, uu = sp.Rational(5, 4), sp.Rational(3, 5)
s = sp.sqrt(3) / 2
def boosted(mm, vel, B):
    gg = 1 / sp.sqrt(1 - vel**2)
    return mm * gu * gg * (1 - uu * vel) - B
res = boosted(1, s, sp.Rational(1, 2)) + boosted(1, -s, sp.Rational(1, 2)) - boosted(3, 0, 0)
assert sp.simplify(res - (gu - 1)) == 0

# W1: unseen body, B = 0 everywhere
g54 = sp.Rational(5, 4)
assert 3 == 2 * g54 + sp.Rational(1, 2)
assert 2 * (g54 - 1) == sp.Rational(1, 2) and 3 - 2 == 1
# W3: two one-frame reactions need two different K
Kc = sp.symbols('Kc')
r1 = sp.solve(2 * 3 - 2 * 1 - (3 - 2) / Kc, Kc)
r2 = sp.solve(3 * 3 - 2 * 1 - (3 - 2) / Kc, Kc)
assert r1 == [sp.Rational(1, 4)] and r2 == [sp.Rational(1, 7)]

# W2 family
uu2 = sp.Rational(3, 5)
S = uu2 / sp.sqrt(1 - uu2**2)
alpha = sp.sqrt(S**2 / (2 + 3 * S**2))
radius = S * sp.sqrt(2 + 3 * S**2)
Pf, Hf = solve_circle(radius, uu2 / radius)
assert all(sp.simplify(at(c, sp.pi / 3)) == 0 for c in Pf)
assert sp.simplify(at(Hf, 0) - 2 * A * sp.sqrt(1 - uu2**2) / (2 + uu2**2)) == 0

# R1: q must vanish for d >= 2
q = sp.symbols('q1:4')
eqs = [int(i == n) * q[j] - int(j == n) * q[i] for n in range(3) for i in range(3) for j in range(3)]
assert sp.solve(eqs, q, dict=True) == [{q[0]: 0, q[1]: 0, q[2]: 0}]

# R1 countermodel: boost invariant but not translation invariant
x, tt, u = sp.symbols('x tt u')
inv = (gu * (x - uu * tt))**2 - (gu * (tt - uu * x))**2
assert sp.expand(inv - (x**2 - tt**2)) == 0
print('PASS R220 F05')

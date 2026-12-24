"""Independent exact checks for the R278 review.

No author code is imported. The live register is not read: the ledger is taken
from commit 1394edc with `git show` (read only).
"""
import copy
import json
import pathlib
import subprocess

from sympy import I, Matrix, Rational, cos, diff, eye, integrate, pi, simplify, sin, solve, sqrt, symbols, zeros

ROOT = pathlib.Path(__file__).resolve().parents[2]

# 1. F01. One travelling mode of a quadratic first-order action with dispersion left free.
w, k, a, b, d, g, B, th = symbols('w k a b d g B th', positive=True)
q, qt, qx = B * cos(th), w * B * sin(th), -k * B * sin(th)
L = a * qt**2 / 2 - b * qx**2 / 2 - g * q**2 / 2 + d * qt * qx      # d breaks boost symmetry
pt_, px_ = a * qt + d * qx, -b * qx + d * qt
avg = lambda f: integrate(f.expand(), (th, 0, 2 * pi)) / (2 * pi)
E, P = avg(pt_ * qt - L), avg(-pt_ * qx)
gsol = solve(a * w**2 - b * k**2 - 2 * d * w * k - g, g)[0]          # dispersion relation
assert simplify((E * k - P * w).subs(g, gsol)) == 0
assert simplify((E * k - P * w).subs(g, gsol + 1)) != 0              # negative control: off shell
# Conserved energy of the time derivative field: factor w^2, momentum unchanged.
assert simplify((w**2 * E * k - P * w).subs(g, gsol).subs({a: 1, b: 1, d: 0, w: 2, k: 1, B: 1})) != 0

# 2. F02 theorem A. Lorentz boost, symbolic speed, offset c0.
lam, c0, G0, Gx, Px, v = symbols('lam c0 G0 Gx Px v')
gam = 1 / sqrt(1 - v**2)
sol = solve(lam * gam * (G0 - v * Gx) + c0 - gam * (lam * G0 + c0 - v * Px), Px)[0]
rest = simplify(sol - lam * Gx)
assert simplify(rest.subs(v, Rational(3, 5)) + rest.subs(v, -Rational(3, 5))) == 0
assert solve(rest.subs(v, Rational(3, 5)), c0) == [0]
# Galilean: c0 drops out of the boost law, so the theorem does not fix it.
mu, m, G, Pm = symbols('mu m G Pm')
gal = (lam * (G0 - v * G + mu * v**2 / 2) + c0) - (lam * G0 + c0 - v * Pm + m * v**2 / 2)
assert c0 not in gal.expand().free_symbols
s = solve([gal.subs(v, 1), gal.subs(v, -1)], [Pm, m], dict=True)[0]
assert simplify(s[Pm] - lam * G) == 0 and simplify(s[m] - lam * mu) == 0

# 3. The f(M^2) model keeps the ratio P/E = G/G0 on every joint eigenvector.
g0, g1, M0 = symbols('g0 g1 M0', positive=True)
f = 1 + (g0**2 - g1**2) / M0**2
assert simplify((f * g1) * g0 - (f * g0) * g1) == 0
assert f.subs(g1, g0) == 1                  # one massless quantum: the model equals P = G, E = G0
assert f.subs({g0: 2, g1: 1, M0: 1}) != 1   # a massive quantum: common factor differs from 1

# 4. Given E = lam G0, the momentum half of MCV is equivalent to P = lam G.
#    Two dimensions, general linear P = A (G0, G1): demand P_mu = Lambda P for the boost.
A0, A1 = symbols('A0 A1')
Lb = Matrix([[5, -3], [-3, 5]]) / 4
M = Matrix([[lam, 0], [A0, A1]])            # (E, P) = M (G0, G1)
eqs = list(M * Lb - Lb * M)
assert solve(eqs, [A0, A1], dict=True) == [{A0: 0, A1: lam}]

# 5. F03. Unitary: mean conservation in every state gives [S, P] = 0.
#    A mere isometry obeys V^+ P V = P and still spreads P.
Pin = Matrix([[0]])
V = Matrix([1, 1]) / sqrt(2)
Pout = Matrix.diag(1, -1)
assert V.H * V == eye(1) and simplify(V.H * Pout * V - Pin) == zeros(1)
assert simplify(V.H * Pout**2 * V - Pin**2) != zeros(1)
# Polarisation: diagonal values on e_i, e_i+e_j, e_i+i e_j fix a matrix.
x = symbols('x0:4')
X = Matrix(2, 2, x)
vs = [Matrix([1, 0]), Matrix([0, 1]), Matrix([1, 1]), Matrix([1, I])]
assert solve([(u.H * X * u)[0] for u in vs], x, dict=True) == [dict.fromkeys(x, 0)]

# 6. F03 countermodel extended to all states: Phi+(P) = V P V + Q P Q = P when [V, P] = 0.
Pt = Matrix.diag(0, 1, 2)
Vp = Matrix.diag(1, 0, 0)
assert Vp * Pt * Vp + (eye(3) - Vp) * Pt * (eye(3) - Vp) == Pt

# 7. F04. The preparation dependent constant lam_psi breaks "one constant per species".
assert len({Rational(1, n) for n in (1, 2, 3)}) > 1
# Two-rung mode: amplitude turns at frequency 1, ladder ends.
Jz = Matrix.diag(1, -1) / 2
lower = Matrix([[0, 0], [1, 0]])
assert Jz * lower - lower * Jz == -lower and lower**2 == zeros(2)


# 8. Ledger at 1394edc, rule written again here.
def show(path):
    return subprocess.run(['git', '-C', str(ROOT), 'show', '1394edc:' + path],
                          capture_output=True, text=True, check=True).stdout


data = json.loads(show('reconstruction/premises.json'))


def base(d_, case, trail=()):
    assert case not in trail
    out = set()
    for key, (verdict, _) in d_['laws'][case]['verdicts'].items():
        if verdict != 'REDUNDANT':
            src = d_['premises'][key].get('from')
            out |= base(d_, src, trail + (case,)) if src else {key}
    return out


union = lambda d_: set().union(*(base(d_, c) for c in d_['laws']))
u = union(data)
assert len(data['laws']) == 50 and len(u) == 275
new = copy.deepcopy(data)
new['laws']['FR43']['verdicts']['FLO'][0] = 'REDUNDANT'
new['laws']['FR05']['verdicts']['QNT'][0] = 'REDUNDANT'
after = union(new)
assert u - after == {'FLO'} and len(after) == 274
assert 'MCV' not in u and 'MMR' not in u
assert len(after | {'MCV'}) == 275
assert len(after | {'MCV', 'MMR'}) == 276     # if the case page rows are all registered
assert 'QNT' in base(new, 'FR05') and {'SPC', 'QNT'} <= base(new, 'FR43')
print('SPC users:', sorted(c for c in data['laws'] if 'SPC' in base(data, c)))
print('QNT users:', sorted(c for c in data['laws'] if 'QNT' in base(data, c)))

# 9. Campbell et al.: n hbar k_vac equals hbar k_medium when k_medium = n k_vac.
n, kv, h = symbols('n kv h', positive=True)
assert simplify(n * h * kv - h * (n * kv)) == 0

# 10. Second round. Equal steps with the mean ratio give a constant per mode, not P = lam G:
#     two modes with constants 1 and 2 obey both and no single lam fits.
k1, k2, l = symbols('k1 k2 l')
G1, G2 = Matrix.diag(0, 1, 0, 1), Matrix.diag(0, 0, 1, 1)     # step numbers of two modes
two = 1 * k1 * G1 + 2 * k2 * G2
assert solve(list(two - l * (k1 * G1 + k2 * G2)), [l, k1, k2], dict=True)
assert all(sol.get(k1) == 0 or sol.get(k2) == 0 for sol in solve(list(two - l * (k1 * G1 + k2 * G2)), [l, k1, k2], dict=True))

# 11. Second round. Galilean converse: P = lam G and E = lam G0 + c0 give both boost laws with m = lam mu.
E0 = lam * G0 + c0
boosted = lam * (G0 - v * G + mu * v**2 / 2) + c0
assert simplify(boosted - (E0 - v * (lam * G) + (lam * mu) * v**2 / 2)) == 0
assert simplify(lam * (G - mu * v) - (lam * G - (lam * mu) * v)) == 0

print('PASS R278 independent review')

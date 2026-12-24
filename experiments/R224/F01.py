"""R224/F01: rest release in a static metric, m_p/m_i and universality."""
import sympy as sp

t, c = sp.Symbol("t"), sp.Symbol("c", positive=True)
x, z = sp.symbols("x z", real=True)

# Euler-Lagrange equations in two space dimensions, general diagonal h, then v = 0.
X, Z = sp.Function("X")(t), sp.Function("Z")(t)
N, A, V, h1, h2 = (sp.Function(n)(X, Z) for n in ("N", "A", "V", "h1", "h2"))
vx, vz = X.diff(t), Z.diff(t)
L = -A * sp.sqrt(N**2 - (h1 * vx**2 + h2 * vz**2) / c**2) - V
for q, h in ((X, h1), (Z, h2)):
    eq = sp.diff(L.diff(q.diff(t)), t) - L.diff(q)
    rest = eq.subs({X.diff(t, 2): sp.Symbol("ax"), Z.diff(t, 2): sp.Symbol("az")}).subs({vx: 0, vz: 0}).doit()
    a = sp.Symbol("ax" if q == X else "az")
    target = A * h * a / (c**2 * sp.sqrt(N**2)) + sp.diff(A * sp.sqrt(N**2) + V, q)
    assert sp.simplify(rest - target) == 0

# m_p/m_i = 1 + dlnA/dlnN from the holding force.
n, m_c = sp.Function("n", positive=True)(z), sp.Symbol("k")
a_of_n = sp.Function("F", positive=True)(n)
F_hold = a_of_n * sp.diff(sp.log(a_of_n * n), z)
g = -c**2 * sp.diff(sp.log(n), z)
mp = -F_hold / g
s = sp.diff(sp.log(a_of_n), z) / sp.diff(sp.log(n), z)
assert sp.simplify(mp / (a_of_n / c**2) - (1 + s)) == 0

# Weak field: coordinate acceleration and the leading term.
Phi = sp.Function("Phi")(z)
Af = sp.Function("A", positive=True)
Nw = sp.sqrt(1 + 2 * Phi / c**2)
acc = -c**2 * Nw**2 * sp.diff(sp.log(Af(Phi) * Nw), z)
claim = -(sp.diff(Phi, z) + (1 + 2 * Phi / c**2) * c**2 * sp.diff(sp.log(Af(Phi)), z))
assert sp.simplify(acc - claim) == 0
# negative control: dropping the (1+2Phi/c^2) factor is wrong
assert sp.simplify(acc - (-(sp.diff(Phi, z) + c**2 * sp.diff(sp.log(Af(Phi)), z)))) != 0

# Universality: difference is the log gradient of the ratio; a common factor drops out.
AX, AY, Om, Nn = (sp.Function(k, positive=True)(z) for k in ("AX", "AY", "Om", "N"))
acc = lambda a: -c**2 * sp.diff(sp.log(a * Nn), z)
assert sp.simplify(sp.expand_log(acc(AX) - acc(AY) + c**2 * sp.diff(sp.log(AX / AY), z), force=True)) == 0
assert sp.simplify(sp.expand_log((acc(Om * AX) - acc(Om * AY)) - (acc(AX) - acc(AY)), force=True)) == 0
# negative control: a species factor does not drop out
assert sp.simplify(sp.expand_log(acc(Om * AX) - acc(AY) - (acc(AX) - acc(AY)), force=True)) != 0

# K -> 0 at fixed m with rest offset B.
K, m, B, v, P = sp.symbols("K m B v Phi")
L0 = -(m / K + B) * sp.sqrt((1 + K * P) ** 2 - K * v**2)
assert sp.limit(L0 + m / K, K, 0, "+") == m * v**2 / 2 - m * P - B
print("PASS F01")

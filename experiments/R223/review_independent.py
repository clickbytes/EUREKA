"""Independent exact checks for the R223 review. No author code is imported."""
import sympy as sp

R = sp.Rational


def boost(i, D):
    X = sp.zeros(D + 1)
    X[0, i] = X[i, 0] = 1
    return X


def rot(i, j, D):
    X = sp.zeros(D + 1)
    X[i, j], X[j, i] = -1, 1
    return X


def fixed_dim(k, D):
    """Vectors fixed by the Lie algebra of the stabilizer of k (k as a vector)."""
    gens = [boost(i, D) for i in range(1, D + 1)]
    gens += [rot(i, j, D) for i in range(1, D + 1) for j in range(i + 1, D + 1)]
    M = sp.Matrix.hstack(*[g * k for g in gens])
    stab = [sum((c[a] * gens[a] for a in range(len(gens))), sp.zeros(D + 1))
            for c in M.nullspace()]
    if not stab:
        return D + 1
    return D + 1 - sp.Matrix.vstack(*stab).rank()


# (a) timelike and null, D = 1..4
for D in (1, 2, 3, 4):
    want = 2 if D == 1 else 1
    assert fixed_dim(sp.Matrix([1] + [0] * D), D) == want
    assert fixed_dim(sp.Matrix([1, 1] + [0] * (D - 1)), D) == want

# Galilean massive body in D = 1: an equivariant scalar-phase map exists.
w, u, m = sp.symbols("w u m")
k = sp.symbols("k", nonzero=True)
P = lambda w_, k_: m * w_ / k_
assert sp.simplify(P(w - u * k, k) - (P(w, k) - m * u)) == 0
assert sp.simplify(P(w, -k) + P(w, k)) == 0

# (b) anisotropic degree-one s also satisfies the residual condition (2D)
x, y = sp.symbols("x y", positive=True)
r = sp.sqrt(x**2 + y**2)
s = x**3 / r**2
q = sp.Matrix([s.diff(x), s.diff(y)])
gradW = sp.Matrix([x, y]) / sp.sqrt(1 + r**2)
assert all(sp.simplify(z) == 0 for z in q.jacobian([x, y]).T * gradW)


# (c) threshold model: the three-wave vertex is degenerate ...
def nullity(configs, N):
    rows = []
    for c in configs:
        block = sp.zeros(len(c[0][2]), N)
        for i, n, kv in c:
            block[:, i] += n * sp.Matrix(kv)
        assert block * sp.ones(N, 1) == sp.zeros(len(c[0][2]), 1)
        rows.append(block)
    return len(sp.Matrix.vstack(*rows).nullspace())


three = [(0, 1, (1, 0)), (1, 1, (2, 0)), (2, -1, (3, 0))]
assert nullity([three], 3) == 2
# ... but 1+2 -> 1+2 on the same shells, with momentum transfer, forces lambda1 = lambda2.
# mu = 1 and mu = 2, exact boosted on-shell vectors.
a0 = (R(5, 3), R(4, 3))          # mu = 1, velocity 4/5
b0 = (R(10, 3), -R(8, 3))        # mu = 2
tot = (a0[0] + b0[0], a0[1] + b0[1])
# 1+1 elastic scattering: momenta are reflected in the centre-of-mass frame
T = sp.Matrix(tot)
M2 = T[0] ** 2 - T[1] ** 2
a = sp.Matrix(a0)
eta = sp.diag(1, -1)
a1 = 2 * (a.T * eta * T)[0] / M2 * T - a
b1 = T - a1
for v, mu2 in ((a1, 1), (b1, 4)):
    assert sp.simplify(v[0] ** 2 - v[1] ** 2 - mu2) == 0 and v[0] > 0
assert a1 != a
elastic = [(0, 1, a0), (1, 1, b0), (0, -1, tuple(a1)), (1, -1, tuple(b1))]
assert nullity([elastic], 3) == 2            # lambda1 = lambda2, lambda3 not yet used
assert nullity([elastic, three], 3) == 1     # all three equal

# (d) unit counting: the (1,2,1) model violates (B) as written with vertex integers
k1, k2 = sp.Matrix([5, 3]), sp.Matrix([5, -3])
k3 = k1 + k2
lam = (1, R(1, 2), 1)
p = [l * v for l, v in zip(lam, (k1, k2, k3))]
assert p[0] + p[1] - p[2] != sp.zeros(2, 1)        # sum n_i p_i with n = (1,1,-1)
assert p[0] + 2 * p[1] - p[2] == sp.zeros(2, 1)    # only with transition (1,2,1)

# premise (D): lambda_i = J_i with arbitrary J violates (B)+(C) at the vertex
J = (2, 3, 5)
assert J[0] * k1 + J[1] * k2 - J[2] * k3 != sp.zeros(2, 1)
# a countermodel that does satisfy (A)-(C),(E): the common factor depends on the state
for state_factor in (1, 2):
    assert state_factor * k1 + state_factor * k2 - state_factor * k3 == sp.zeros(2, 1)

# (e) a superposition has no single omega; a secular zero mode has E != J omega
w1, w2, J1, J2 = 1, 3, 1, 1
assert (w1 * J1 + w2 * J2) not in (w1 * (J1 + J2), w2 * (J1 + J2))
v = sp.symbols("v", positive=True)
assert v**2 / 2 != 0                                # free mode q = v t: E > 0, omega = 0
# |phi|^4 plane wave (c = a = V = 1)
kk, mu, g, A = sp.symbols("kk mu g A", positive=True)
om = sp.sqrt(kk**2 + mu**2 + 2 * g * A**2)
E = A**2 * (om**2 + kk**2 + mu**2 + g * A**2)
Jn = 2 * om * A**2
assert sp.simplify(E - om * Jn + g * A**4) == 0

# recoil: with phase matching and lambda_X != lambda_gamma momentum is not conserved
lg, lX, kg = sp.symbols("lg lX kg", positive=True)
assert (lX * kg - lg * kg).subs({lg: 1, lX: 2, kg: 1}) != 0

print("PASS R223 review_independent")

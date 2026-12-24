"""R218 independent review: exact checks written from the reviewer's derivation.

Sections F01-F05 do not use the authors' code. The last block of F04 imports the
authors' inverse.identify only to compare its accept/reject decision with the
reviewer's criterion on an exact rational grid.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
import sys

import sympy as sp

X = sp.symbols("t x y z", real=True)
T = X[0]
S = X[1:]
c = sp.symbols("c", positive=True)
q = sp.symbols("q", real=True, nonzero=True)
eta = sp.diag(-1, 1, 1, 1)


def zero(expr):
    values = expr if isinstance(expr, sp.MatrixBase) else [expr]
    for value in values:
        assert sp.simplify(value) == 0, value


def nonzero(expr):
    values = expr if isinstance(expr, sp.MatrixBase) else [expr]
    assert any(sp.simplify(value) != 0 for value in values)


def fun(name):
    return sp.Function(name)(*X)


# F01: Euler-Lagrange residual in four dimensions, x^0 = ct.
def f01():
    def d(f, mu):
        return sp.diff(f, X[mu]) / (c if mu == 0 else 1)

    m = fun("m")
    phi = fun("phi")
    a3 = [fun(f"A{i}") for i in (1, 2, 3)]
    A = [-phi / c, *a3]
    E = [-sp.diff(phi, S[i]) - sp.diff(a3[i], T) for i in range(3)]
    F = sp.Matrix(4, 4, lambda i, j: d(A[j], i) - d(A[i], j))
    for i in range(3):
        zero(F[i + 1, 0] - E[i] / c)
    # boost with gamma = 5/3, direction (2,2,1)/3
    U = c * sp.Matrix([Q(5, 3), Q(8, 9), Q(8, 9), Q(4, 9)])
    U_low = eta * U
    zero((U.T * eta * U)[0] + c**2)
    dm = sp.Matrix([d(m, mu) for mu in range(4)])
    P = sp.eye(4) + U * U_low.T / c**2
    acc = -c**2 * P * eta * dm / m + q / m * eta * F * U
    zero((U_low.T * acc)[0])
    # d(m U_mu + q A_mu)/dtau = -c^2 d_mu m + q (d_mu A_nu) U^nu
    for mu in range(4):
        left = sum(U[n] * d(m, n) for n in range(4)) * U_low[mu] + m * (eta * acc)[mu]
        left += q * sum(U[n] * d(A[mu], n) for n in range(4))
        right = -c**2 * dm[mu] + q * sum(d(A[n], mu) * U[n] for n in range(4))
        zero(left - right)
    # gauge: F unchanged
    chi = fun("chi")
    B = [A[mu] + d(chi, mu) for mu in range(4)]
    zero(sp.Matrix(4, 4, lambda i, j: d(B[j], i) - d(B[i], j)) - F)
    # rest release, and the wrong sign of F_i0 as negative control
    rest = sp.Matrix([c, 0, 0, 0])
    P0 = sp.eye(4) + rest * (eta * rest).T / c**2
    a0 = -c**2 * P0 * eta * dm / m + q / m * eta * F * rest
    zero(a0[0])
    for i in range(3):
        zero(a0[i + 1] + c**2 * sp.diff(m, S[i]) / m - q * E[i] / m)
    nonzero(a0[1] + c**2 * sp.diff(m, S[0]) / m + q * E[0] / m)


# F02: parity, weighted combination, false signal.
def f02():
    mp, mm = sp.symbols("mp mm", positive=True)
    sp_, sm, w = sp.symbols("sp sm w", real=True)  # sp = grad ln m+
    ap = -c**2 * sp_ + q * w / mp
    am = -c**2 * sm - q * w / mm
    even, odd = (ap + am) / 2, (ap - am) / 2
    zero(even.subs({mm: mp, sm: sp_}) + c**2 * sp_)
    zero(odd.subs({mm: mp, sm: sp_}) - q * w / mp)
    # mass-weighted sum removes the field even for unequal masses
    zero(mp * ap + mm * am + c**2 * (mp * sp_ + mm * sm))
    # proportional profiles: equal log gradients, still a false term
    k = sp.symbols("k", positive=True)
    leak = even.subs({mm: k * mp, sm: sp_}) + c**2 * sp_
    zero(leak - q * w / (2 * mp) * (1 - 1 / k))
    nonzero(leak.subs(k, 2))
    # equal values and gradients, unequal Hessians: no field leak in J(even),
    # but J(even) is only the mean Hessian
    x = S[0]
    m1 = sp.exp(x + x**2)
    m2 = sp.exp(x + 3 * x**2)
    E = 2 + x
    B = -c**2 * sp.diff(sp.log(m1 * m2), x) / 2 + E * (1 / m1 - 1 / m2) / 2
    slope = sp.diff(B, x).subs(x, 0)
    zero(slope + c**2 * 4)
    nonzero(slope + c**2 * sp.diff(sp.log(m1), x, 2))
    # equal values only: field leak survives in J(even)
    m3, m4 = sp.exp(x), sp.exp(-x)
    zero(sp.diff(E * (1 / m3 - 1 / m4) / 2, x).subs(x, 0) + 2)


# F03: gradients with general functions in three dimensions.
def f03():
    Lam, v = fun("Lam"), fun("v")
    E = sp.Matrix([fun(f"E{i}") for i in (1, 2, 3)])
    rows = [(1, 2), (3, 1)]
    charges = sp.symbols("q1 q2", positive=True)
    m = [a * Lam + b * v for a, b in rows]

    def grad(f):
        return sp.Matrix([sp.diff(f, s) for s in S])

    B = [-c**2 * grad(mi) / mi for mi in m]
    D = [qq * E / mi for qq, mi in zip(charges, m)]
    for qq, mi, Bi, Di in zip(charges, m, B, D):
        zero(Di.jacobian(S) - qq / mi * E.jacobian(S) - Di * Bi.T / c**2)
    G = sum((s * D[i].jacobian(S).T * D[i] / D[i].dot(D[i])
             for i, s in ((1, 1), (0, -1))), sp.zeros(3, 1))
    zero(G - grad(m[0]) / m[0] + grad(m[1]) / m[1])
    zero(B[0] - B[1] + c**2 * G)
    # two-scale Hessian of the even contrast
    delta = sp.log(v / Lam)
    g, H = grad(delta), sp.hessian(delta, S)
    f = [b * v / mi for (_, b), mi in zip(rows, m)]
    J = (B[0] - B[1]).jacobian(S)
    zero(J + c**2 * (f[0] - f[1]) * (H + (1 - f[0] - f[1]) * g * g.T))
    nonzero(J + c**2 * (f[0] - f[1]) * H)


# F04: reviewer's criterion, z = v / Lambda, s_i proportional to |y_i|.
def decide(rows, charges, odd):
    """Return ('reject',), ('neutral',), ('zero',), ('free',) or ('z', value)."""
    ys = []
    for row, qq, d in zip(rows, charges, odd):
        if qq == 0:
            if any(d):
                return ("reject",)
        else:
            ys.append((row, [Q(component) / qq for component in d]))
    if not ys:
        return ("neutral",)
    if not any(any(y) for _, y in ys):
        return ("zero",)
    if not all(any(y) for _, y in ys):
        return ("reject",)
    ref = ys[0][1]
    norm = sum(r * r for r in ref)
    data = []
    for row, y in ys:
        s = sum(a * b for a, b in zip(y, ref)) / norm
        if s <= 0 or [s * r for r in ref] != y:
            return ("reject",)
        data.append((s * row[0], s * row[1]))  # s_i (a_i + b_i z) is common
    z = None
    for A, B in data[1:]:
        dA, dB = A - data[0][0], B - data[0][1]
        if dA == 0 and dB == 0:
            continue
        if dA * dB >= 0:  # covers one zero coefficient and z <= 0
            return ("reject",)
        candidate = -dA / dB
        if z not in (None, candidate):
            return ("reject",)
        z = candidate
    return ("free",) if z is None else ("z", z)


def f04():
    values = [Q(0), Q(1), Q(2)]
    rows = [r for r in product(values, values) if any(r)]
    # completeness on a rational grid: forward data are accepted and z recovered
    for r1, r2 in product(rows, rows):
        for z in (Q(1, 3), Q(1), Q(5, 2)):
            m = [a + b * z for a, b in (r1, r2)]
            odd = [[2 / m[0], -1 / m[0]], [-6 / m[1], 3 / m[1]]]
            out = decide([r1, r2], [Q(1), Q(-3)], odd)
            proportional = r1[0] * r2[1] == r1[1] * r2[0]
            assert out == (("free",) if proportional else ("z", z)), (r1, r2, z, out)
    # endpoints and outside values are rejected
    pair = [(Q(1), Q(1)), (Q(1), Q(2))]
    for ratio in (Q(1), Q(2), Q(1, 2), Q(3)):  # m2/m1 lies strictly in (1,2)
        assert decide(pair, [1, 1], [[Q(1)], [1 / ratio]]) == ("reject",)
    assert decide(pair, [1, 1], [[Q(1)], [Q(2, 3)]]) == ("z", Q(1))
    # common scale, and calibrated |E| with free z leaves (Lambda, v) free
    prop = [(Q(1), Q(2)), (Q(2), Q(4))]
    for Lam, z in ((Q(5), Q(1)), (Q(3), Q(2))):
        assert Lam * (1 + 2 * z) == 15
        assert [Q(30) / (Lam * (a + b * z)) for a, b in prop] == [2, 1]
    assert decide(prop, [1, 1], [[Q(2)], [Q(1)]]) == ("free",)
    # even means can fix z when the charged odd rows cannot
    z = sp.symbols("z", positive=True)
    alpha, beta = Q(1), Q(2)
    fr = [sp.Integer(0), sp.Integer(1), z / (1 + z)]
    third = alpha + Q(3, 4) * beta  # generated at z = 3
    assert sp.solve(alpha + fr[2] * beta - third, z) == [3]

    # differential comparison with the authors' decision procedure
    path = Path(__file__).resolve().parent / "inverse.py"
    spec = importlib.util.spec_from_file_location("r218_inverse", path)
    theirs = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(theirs)
    signals = [Q(0), Q(1), Q(-1), Q(2), Q(1, 2), Q(2, 3)]
    cases = 0
    for r1, r2, q1, q2, d1, d2 in product(rows, rows, (Q(0), Q(1), Q(-1)),
                                          (Q(1), Q(-1)), signals, signals):
        odd = [(d1, Q(0), Q(0)), (d2, Q(0), Q(0))]
        mine = decide([r1, r2], [q1, q2], odd)
        try:
            zz, ref, _ = theirs.identify([r1, r2], [q1, q2], odd)
            other = ("z", zz) if zz is not None else (("free",) if ref else ("open",))
        except ValueError:
            other = ("reject",)
        if mine[0] in ("neutral", "zero"):
            mine = ("open",)
        assert mine == other, (r1, r2, q1, q2, d1, d2, mine, other)
        cases += 1
    assert cases == 8 * 8 * 3 * 2 * 36


# F05: Christoffel symbols and Maxwell density from the metrics themselves.
def christoffel(g):
    inv = g.inv()
    return [[[sum(inv[a, d] * (sp.diff(g[d, b], X[e]) + sp.diff(g[d, e], X[b])
                               - sp.diff(g[b, e], X[d])) for d in range(4)) / 2
              for e in range(4)] for b in range(4)] for a in range(4)]


def f05():
    # units c = 1; flat base metric, general positive conformal factor
    W = sp.Function("Om", positive=True)(*X)
    g = W**2 * eta
    Gam = christoffel(g)
    U = sp.Matrix([Q(5, 3), Q(8, 9), Q(8, 9), Q(4, 9)])
    dl = sp.Matrix([sp.diff(W, s) / W for s in X])
    P = sp.eye(4) + U * (eta * U).T
    a = sp.Matrix(sp.symbols("a0:4"))  # dU/dtau of the original path
    # for Ut = U/W: dUt/dtau_t = (a - U (U.dl)) / W^2
    lhs = (a - U * dl.dot(U)) / W**2 + sp.Matrix(
        [sum(Gam[i][j][k] * U[j] * U[k] for j in range(4) for k in range(4)) / W**2
         for i in range(4)])
    zero(lhs - (a + P * eta * dl) / W**2)
    f = sp.symbols("f0:6")
    Fc = sp.Matrix([[0, f[0], f[1], f[2]], [-f[0], 0, f[3], f[4]],
                    [-f[1], -f[3], 0, f[5]], [-f[2], -f[4], -f[5], 0]])
    m0 = sp.symbols("m0", positive=True)
    force = q / (m0 * W) * eta * Fc * U
    on_shell = lhs.subs(dict(zip(a, -P * eta * dl + force)), simultaneous=True)
    zero(on_shell - q / m0 * g.inv() * Fc * (U / W))
    # non-universal profile: one metric leaves a force on the second species
    other = sp.Function("W2", positive=True)(*X)
    dl2 = sp.Matrix([sp.diff(other, s) / other for s in X])
    nonzero((P * eta * (dl - dl2)).subs({W: 1, other: sp.exp(X[1])}).doit())
    # Maxwell density for general A over a non-flat diagonal metric
    N = sp.Function("N", positive=True)(*X)
    base = sp.diag(-N**2, 1, 1, 1)
    A = [fun(f"a{i}") for i in range(4)]
    F = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], X[i]) - sp.diff(A[i], X[j]))

    def density(metric, root):
        inv = metric.inv()
        return root * inv * F * inv.T

    zero(density(W**2 * base, W**4 * N) - density(base, N))
    # negative control: in five dimensions the density is not invariant
    base5 = sp.diag(-1, 1, 1, 1, 1)
    F5 = sp.zeros(5)
    F5[0, 1], F5[1, 0] = -1, 1
    inv5 = (W**2 * base5).inv()
    nonzero(W**5 * inv5 * F5 * inv5.T - base5 * F5 * base5)
    # sign of the sourced equation: div_mu F^{mu 0} = -div E / c, c = 1
    phi = sp.Function("phi")(*S)
    Fs = sp.Matrix(4, 4, lambda i, j: sp.diff([-phi, 0, 0, 0][j], X[i])
                   - sp.diff([-phi, 0, 0, 0][i], X[j]))
    up = eta * Fs * eta
    divE = -sum(sp.diff(phi, s, 2) for s in S)
    zero(sum(sp.diff(up[i, 0], X[i]) for i in range(4)) + divE)


if __name__ == "__main__":
    f01()
    f02()
    f03()
    f04()
    f05()
    print("PASS R218 independent review F01-F05")

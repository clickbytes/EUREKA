#!/usr/bin/env python3
"""Exact response, error-box, and rank-two rejection controls for R545."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def determinant_range(ix, iz, iw):
    """Bounds on XW-Z² over an independent coefficient box."""
    products = [x*w for x in ix for w in iw]
    squares = [z**2 for z in iz]
    if iz[0] <= 0 <= iz[1]:
        squares.append(0)
    return min(products)-max(squares), max(products)-min(squares)


def main():
    t, T = sp.symbols("t T", positive=True, real=True)
    s = t / T
    H = sp.Rational(2, 3) / t
    Q = 1 / T**2
    f = sp.sin(s) / s
    g = sp.cos(s) / s
    ode = lambda h: sp.diff(h, t, 2) + 3 * H * sp.diff(h, t) + Q * h
    require(sp.simplify(sp.trigsimp(ode(f))) == 0, "AP1 sine basis solves expanding equation")
    require(sp.simplify(sp.trigsimp(ode(g))) == 0, "AP1 cosine basis solves expanding equation")

    # AP1/AP4 exact point-gate response matrix and full inverse control.
    pts = (sp.pi, 2 * sp.pi, sp.pi / 2, sp.pi / 4)
    rows = []
    for s0 in pts:
        ff = sp.sin(s0) / s0
        gg = sp.cos(s0) / s0
        rows.append([1, sp.simplify(ff**2), sp.simplify(2 * ff * gg), sp.simplify(gg**2)])
    C = sp.Matrix(rows)
    require(C == sp.Matrix([
        [1, 0, 0, 1 / sp.pi**2],
        [1, 0, 0, 1 / (4 * sp.pi**2)],
        [1, 4 / sp.pi**2, 0, 0],
        [1, 8 / sp.pi**2, 16 / sp.pi**2, 8 / sp.pi**2],
    ]), "AP4 explicit response matrix")
    require(sp.factor(C.det()) == -48 / sp.pi**6, "AP4 nonzero determinant")
    Ci = sp.simplify(C.inv())
    norms = [sp.simplify(sum(abs(v) for v in Ci.row(i))) for i in range(4)]
    require(norms == [sp.Rational(5, 3), 2 * sp.pi**2 / 3,
                      13 * sp.pi**2 / 8, 8 * sp.pi**2 / 3],
            "AP2 exact inverse row L1 norms")
    require(sp.simplify(Ci * C - sp.eye(4)) == sp.zeros(4), "AP2 inverse identity")

    # AP4: exact rank-two record and deterministic positive error budget.
    theta0 = sp.Matrix([7, 1, 0, sp.Rational(1, 2)])
    readings = sp.simplify(C * theta0)
    require(sp.simplify(Ci * readings - theta0) == sp.zeros(4, 1), "AP4 exact witness recovery")
    require(theta0[1] * theta0[3] - theta0[2] ** 2 == sp.Rational(1, 2),
            "AP4 witness rank-two determinant")
    epsilon = sp.Rational(3, 1) / (64 * sp.pi**2)
    radii = [sp.simplify(epsilon * norms[i]) for i in (1, 2, 3)]
    require(radii == [sp.Rational(1, 32), sp.Rational(39, 512), sp.Rational(1, 8)],
            "AP4 nonzero error coefficient radii")
    # Enclose all determinant values in the worst common radius 1/8 box.
    det_lower = sp.Rational(7, 8) * sp.Rational(3, 8) - sp.Rational(1, 8) ** 2
    require(det_lower == sp.Rational(5, 16) and det_lower > 0,
            "AP3/AP4 robust rank-two rejection certificate")

    require(determinant_range((-1, 2), (-2, 1), (-3, 5)) == (-10, 10),
            "AP3 mixed signs and cross term spanning zero")
    require(determinant_range((1, 2), (-3, -2), (2, 3)) == (-7, 2),
            "AP3 negative interval away from zero")
    intervals = [(v-r, v+r) for v, r in zip(theta0[1:], radii)]
    require(determinant_range(*intervals)[0] >= det_lower,
            "AP3 exact radii yield at least the conservative margin")

    # AP5 exact rank deficiency for duplicated normalized gates.
    Cdup = C.copy()
    Cdup[1, :] = Cdup[0, :]
    require(Cdup.rank() < 4, "AP5 duplicated gates are singular")

    print("R545 exact checks: PASS")
    print("AP1 expanding oscillator basis and normalized-gate response form PASS")
    print("AP2 exact inverse and deterministic coefficient error radii PASS")
    print("AP3 interval determinant rejection inequality PASS")
    print("AP4 rank-two expanding witness with epsilon=3/(64 pi^2) PASS")
    print("AP5 duplicated-gate singular control PASS")
    print("Scope: algebraic controls only; no data, fit, or experimental claim")


if __name__ == "__main__":
    main()

"""Exact controls for local composition-contrast inversion in a flat lab."""

import sympy as sp


def simplify(matrix):
    return matrix.applyfunc(sp.factor)


def inverse(t1, t2, f0, f1, f2):
    if len({f0, f1, f2}) != 3:
        raise ValueError("Three distinct fractions are required")
    outer = simplify((t1 - t2) / (f2 - f1))
    hessian = simplify(t1 - (1 - f0 - f1) * outer)
    return hessian, outer


def admissible(outer):
    return outer.is_symmetric() and outer.is_positive_semidefinite and outer.rank() <= 1


def main():
    x, y, z = sp.symbols("x y z", real=True)
    coordinates = sp.Matrix([x, y, z])
    origin = {x: 0, y: 0, z: 0}
    fractions = list(map(sp.Rational, ["1/5", "1/2", "4/5"]))
    f0, f1, f2 = fractions
    q = sp.Matrix([2, -1, 0])
    h = sp.Matrix([[3, 1, 0], [1, -2, 2], [0, 2, 1]])
    outer = q * q.T

    # Dimensionless spatial coordinates X/ell; derivatives below multiply by
    # ell or ell**2 to obtain the displayed rational matrices.
    # This r is positive near the origin and ln(r) has the prescribed jet.
    ratio = 1 + (q.T * coordinates)[0] + (coordinates.T * (h + outer) * coordinates)[0] / 2
    scale = 2 + x + 3*y + z**2
    masses = [scale * (a + b*ratio) for a, b in [(4, 1), (1, 1), (1, 4)]]

    def log_gradient(mass):
        return sp.Matrix([sp.diff(mass, coord).subs(origin) / mass.subs(origin) for coord in coordinates])

    def log_hessian(mass):
        grad = log_gradient(mass)
        return simplify(sp.hessian(mass, coordinates).subs(origin) / mass.subs(origin) - grad * grad.T)

    gradients = [log_gradient(m) for m in masses]
    hessians = [log_hessian(m) for m in masses]
    for i, fi in enumerate(fractions):
        for j, fj in enumerate(fractions):
            assert gradients[i] - gradients[j] == (fi-fj)*q
            assert hessians[i] - hessians[j] == (fi-fj)*(h+(1-fi-fj)*outer)

    t1 = (hessians[1] - hessians[0]) / (f1-f0)
    t2 = (hessians[2] - hessians[0]) / (f2-f0)
    assert t1 == sp.Matrix([[sp.Rational(21,5),sp.Rational(2,5),0],
                            [sp.Rational(2,5),sp.Rational(-17,10),2],
                            [0,2,1]])
    assert t2 == h
    assert inverse(t1, t2, f0, f1, f2) == (h, outer)
    assert inverse(t2, t1, f0, f2, f1) == (h, outer)
    assert inverse(h, h, f0, f1, f2) == (h, sp.zeros(3))

    assert admissible(outer)
    assert admissible(sp.zeros(3))
    assert not admissible(-outer)
    assert not admissible(sp.diag(1,1,0))
    assert not admissible(sp.Matrix([[1,1,0],[0,0,0],[0,0,0]]))
    assert (-q)*(-q).T == outer
    assert q*q.T != sp.zeros(3)
    try:
        inverse(h, h, f0, f1, f1)
    except ValueError:
        pass
    else:
        raise AssertionError("Coincident composition allowed singular inversion")

    # For one nonzero contrast with no first-order measurement, distinct
    # jets give the identical normalized Hessian.
    k1 = 1-f0-f1
    assert (h + k1*outer) == t1
    assert t1 + k1*sp.zeros(3) == t1
    print("PASS R217/F03 direct mass derivatives, inverse, PSD/rank, sign and zero branches")


if __name__ == "__main__":
    main()

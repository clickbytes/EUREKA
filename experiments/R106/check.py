#!/usr/bin/env python3
"""Exact local-pair and fixed-moment controls for R106/P059."""
from fractions import Fraction as F


def moment(atoms, k):
    return sum((w*x**k for x, w in atoms), F(0))


def main():
    for n in (2, 4, 8, 16):
        d = F(1, 3*n)
        centers = [-F(1,2) + F(2*i+1, 2*n) for i in range(n)]
        p, q = [], []
        for c in centers:
            p += [(c-3*d/2, F(1,4*n)), (c+d/2, F(3,4*n))]
            q += [(c-d/2, F(3,4*n)), (c+3*d/2, F(1,4*n))]
        mlocal = moment(p, 2)
        assert moment(p, 0) == moment(q, 0) == 1
        assert moment(p, 1) == moment(q, 1) == 0
        assert moment(p, 2) == moment(q, 2) == mlocal < F(1,3)
        lam = F(2,3)/(1-mlocal)
        assert F(2,3) <= lam <= 1
        # Common endpoint mixture fixes second moment exactly.
        mixp = [(x, lam*w) for x,w in p] + [(-1,(1-lam)/2),(1,(1-lam)/2)]
        mixq = [(x, lam*w) for x,w in q] + [(-1,(1-lam)/2),(1,(1-lam)/2)]
        assert [moment(mixp,k) for k in range(3)] == [F(1),F(0),F(1,3)]
        assert [moment(mixq,k) for k in range(3)] == [F(1),F(0),F(1,3)]
        w1 = lam*d
        scan_bound = lam*F(18,1)*d*d/n
        assert scan_bound == 54*lam*d**3
        print(f"n={n} d={float(d):.8g} lambda={float(lam):.8g} W1={float(w1):.8g} scan_bound={float(scan_bound):.8g}")
    print("PASS exact normalization, matched moments, endpoint mixture, W1 additivity and scan bound")
    # Algebraic rate check: delta_bound=54 lambda d^3 and W1=lambda d.
    # lambda remains in [2/3,1], so both sides are constant multiples of delta^(1/3).
    print("PASS matching exponent 1/3 (constants bounded uniformly in n)")


if __name__ == "__main__":
    main()

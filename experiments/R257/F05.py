"""R257/F05: the algebra behind the leading open target, and what it would touch."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from subs import P, KEPT, USED


def main():
    assert set("QNT CNT SPC OSP NOO".split()) <= KEPT and "EJO" in USED - KEPT
    # one mode, H = (p^2 + w^2 q^2)/2 with [q,p] = i lam: truncated ladder matrices
    N = 8
    lam, w = sp.symbols("lam omega", positive=True)
    a = sp.Matrix(N, N, lambda i, j: sp.sqrt(j) if j == i + 1 else 0)
    q = sp.sqrt(lam / (2 * w)) * (a + a.T)
    p = sp.I * sp.sqrt(lam * w / 2) * (a.T - a)
    H = ((p * p + w**2 * q * q) / 2).applyfunc(sp.expand)
    for n in range(N - 1):  # the last row is spoiled by truncation
        assert sp.simplify(H[n, n] - lam * w * (n + sp.Rational(1, 2))) == 0
        assert all(sp.simplify(H[n, m]) == 0 for m in range(N - 1) if m != n)
    # a coupling with exponent k changes the number of steps by exactly k (first order)
    for k in (1, 2, 3):
        low = a**k
        assert all(low[i, j] == 0 for i in range(N) for j in range(N) if j - i != k)
        assert low[0, k] != 0
    # negative control: the lowest action is lam/2, not zero, so NOO does not follow
    assert sp.simplify(H[0, 0] / w) == lam / 2
    print("PASS F05")


if __name__ == "__main__":
    main()

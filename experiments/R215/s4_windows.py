"""Candidate STO companion checks, for discussion only.

All clocks in a column sample the same events. Counts are unwrapped cycles.
The response law is stipulated. This file is self-contained and reads no labs.
"""
import sympy as sp


def finite_window_minor():
    """Compare two rows and two windows. Assume each row is nonzero."""
    a, b, d, e = sp.symbols("a b d e", nonnegative=True)
    p, q, g, h, L, V, M, N = sp.symbols("p q g h L V M N", positive=True)
    # First factor maps actions in J s to cycles. Last factor acts on columns.
    rows = sp.Matrix([[a, b], [d, e]])
    counts = sp.diag(p, q) * rows * sp.Matrix([[L, M], [V, N]]) * sp.diag(g, h)
    assert sp.expand(counts.det() - p*q*g*h*(a*e-b*d)*(L*N-M*V)) == 0
    cross = counts[0, 0]*counts[1, 1]/(counts[0, 1]*counts[1, 0])
    assert sp.cancel(cross - 1 - (a*e-b*d)*(N/M-V/L)/((a+b*N/M)*(d+e*V/L))) == 0
    return True


def matched_window_controls():
    """Two one-second records. Scale values in J, unit rate coefficients in Hz/J."""
    def integrate(dwell):
        return sp.Matrix([sum(t*x[j] for t, *x in dwell) for j in (0, 1)])

    half = sp.Rational(1, 2)
    flat = integrate([(1, 1, 1)])
    variable = integrate([(half, 1, half), (half, 1, 3*half)])
    assert flat == variable == sp.Matrix([1, 1])
    reweighted = integrate([(half, 1, half), (half, 2, 3)])
    assert reweighted[1]/reweighted[0] == sp.Rational(7, 6)
    # Unit pure responses, two identical histories. A cell-specific readout
    # or letting the second row observe only the high-rate half breaks rank.
    counts = flat.row_join(variable)
    assert counts.rank() == 1
    assert (sp.diag(2, 3)*counts*sp.diag(5, 7)).rank() == 1
    counts[1, 1] *= 2
    assert counts.rank() == 2
    counts[1, 1] = half * (3*half)
    assert counts.rank() == 2
    return True


ALL = [finite_window_minor, matched_window_controls]

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for test in ALL:
        if not test():
            raise AssertionError(test.__name__)
        print("PASS", test.__name__)

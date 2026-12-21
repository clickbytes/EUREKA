"""Exact local controls for R84 T03 Proca trace."""
import sympy as sp


def main():
    eta = sp.diag(-1, 1, 1, 1)
    m, k, a = sp.symbols("m k a", positive=True, nonzero=True)
    w = sp.sqrt(k**2 + m**2)
    beta = k / w
    p1 = sp.Matrix([w, -k, 0, 0])  # covariant momentum for phase wt-kx
    p2 = sp.Matrix([w, k, 0, 0])   # covariant momentum for phase wt+kx
    e1 = sp.Matrix([beta, 1, 0, 0])
    e2 = sp.Matrix([beta, -1, 0, 0])
    assert sp.simplify((p1.T * e1)[0]) == 0
    assert sp.simplify((p2.T * e2)[0]) == 0
    assert sp.simplify(w**2 - k**2 - m**2) == 0
    # Trace: Maxwell part cancels in n=4; the Proca mass term is -m^2 A_mu A^mu.
    A_both = a * (e1 + e2)
    A_split = a * (e1 - e2)
    norm_both = sp.simplify((A_both.T * eta * A_both)[0])
    norm_split = sp.simplify((A_split.T * eta * A_split)[0])
    assert norm_both == -4 * a**2 * beta**2
    assert norm_split == 4 * a**2
    trace_both = sp.simplify(-m**2 * norm_both)
    trace_split = sp.simplify(-m**2 * norm_split)
    assert trace_both > 0 and trace_split < 0
    n = sp.symbols("n", integer=True, positive=True)
    assert sp.simplify((1 - n / 4).subs(n, 4)) == 0
    print("Proca: T= -m^2 A^2; p.epsilon=0 for both modes; omega^2=k^2+m^2")
    print(f"event 1: A^2={norm_both}, T={trace_both} > 0")
    print(f"event 2: A^2={norm_split}, T={trace_split} < 0")
    print("massless Maxwell: (1-n/4)F^2=0 at n=4")
    print("PASS")


if __name__ == "__main__":
    main()

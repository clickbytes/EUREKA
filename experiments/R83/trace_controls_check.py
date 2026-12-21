"""Independent exact symbolic controls for R83 T03/T04."""
import sympy as sp


def main():
    t, x, A, k, xi = sp.symbols("t x A k xi", real=True, nonzero=True)
    phi = A * sp.cos(k * t) * sp.cos(k * x)
    box = lambda f: -sp.diff(f, t, 2) + sp.diff(f, x, 2)
    dphi2 = -sp.diff(phi, t) ** 2 + sp.diff(phi, x) ** 2
    assert sp.simplify(box(phi)) == 0
    trace = sp.expand((6 * xi - 1) * dphi2)
    witness = sp.simplify(dphi2.subs({t: 0, x: sp.pi / (4 * k)}))
    assert witness == A**2 * k**2 / 2
    assert sp.simplify(trace.subs({xi: 0, t: 0, x: sp.pi / (4 * k)}) + A**2 * k**2 / 2) == 0
    assert sp.simplify(trace.subs(xi, sp.Rational(1, 6))) == 0
    n = sp.Symbol("n")
    assert (1 - n / 4).subs(n, 4) == 0

    # Spatial average over one x period: <F_t>_x = -A^2 k sin(2kt)/2.
    # Integrate box(F)=-F_tt+F_xx over periodic x and slab endpoints.
    u, v = sp.symbols("u v", real=True)
    mean_Ft = -A**2 * k * sp.sin(2 * k * t) / 2
    slab = sp.simplify(-(mean_Ft.subs(t, v) - mean_Ft.subs(t, u)))
    short = sp.simplify(slab.subs({u: 0, v: sp.pi / (4 * k)}))
    full = sp.simplify(slab.subs({u: 0, v: sp.pi / k}))
    assert short == A**2 * k / 2
    assert full == 0
    dxi = sp.symbols("Delta_xi", real=True)
    assert sp.simplify(3 * dxi * short - 3 * dxi * A**2 * k / 2) == 0

    print("standing wave: box(phi)=0; at t=0,x=pi/(4k), (dphi)^2=A^2 k^2/2 and T_xi=0=-A^2 k^2/2")
    print("conformal xi=1/6 trace=0; Maxwell trace factor (1-n/4)|n=4=0")
    print("periodic-box integral: slab [0,pi/(4k)] -> A^2 k/2 per transverse area; full period -> 0")
    print("improvement trace difference is 3 Delta_xi times the slab box(phi^2) integral")
    print("PASS")


if __name__ == "__main__":
    main()

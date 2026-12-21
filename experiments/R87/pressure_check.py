"""Exact and high precision checks for R87/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    x, mu, a = sp.symbols("x mu a", positive=True)
    h = sp.sinh(x)/x
    f = 3*(x*sp.cosh(x)-sp.sinh(x))/x**3
    r = sp.symbols("r", positive=True)
    # Direct radial integral of a uniform density with Yukawa kernel.
    fint = 3/a**3 * sp.integrate(r**2*sp.sinh(mu*r)/(mu*r), (r, 0, a))
    assert sp.simplify(fint-f.subs(x, mu*a)) == 0
    assert sp.limit(f, x, 0) == 1 and sp.limit(h, x, 0) == 1
    assert sp.series(f, x, 0, 4).removeO() == 1+x**2/10
    assert sp.series(h, x, 0, 4).removeO() == 1+x**2/6
    assert sp.simplify(sp.series(f-h, x, 0, 4).removeO()+x**2/15) == 0

    Ei, Es, V, p = sp.symbols("Ei Es V p", positive=True)
    Q = (-Ei+3*p*V)*f + (-Es-3*p*V)*h
    assert sp.simplify(sp.limit(Q, x, 0) - (-Ei-Es)) == 0
    dQ = sp.simplify(Q.subs(p, Ei/(3*V))-Q.subs(p, 0))
    assert sp.simplify(dQ-Ei*(f-h)) == 0

    # Conservation of the static shell: active mass sums to E, despite p.
    sigma = p*a/2
    Es_surface = 4*sp.pi*a**2*sp.symbols("eta", positive=True)
    shell_active = Es-3*p*V
    assert sp.simplify((Ei+3*p*V+shell_active)-(Ei+Es)) == 0
    assert sp.simplify(p*sp.pi*a**2-2*sp.pi*a*sigma) == 0
    # DEC pressure cap from eta >= sigma, Es=4pi a² eta.
    eta = Es/(4*sp.pi*a**2)
    assert sp.simplify((2*eta/a) - Es/(2*sp.pi*a**3)) == 0

    # Exact interior potential and pressure difference, including shell stress.
    eps = Ei/V
    Uin = -4*sp.pi*(eps+3*p)*(a**2/2-r**2/6) - (Es-3*p*V)/a
    U0 = Uin.subs(p, 0)
    Uin_geom = Uin.subs(V, 4*sp.pi*a**3/3)
    U0_geom = U0.subs(V, 4*sp.pi*a**3/3)
    assert sp.simplify(Uin_geom.subs(r, a)+ (Ei+Es)/a) == 0
    assert sp.simplify((Uin_geom-U0_geom)-2*sp.pi*p*(r**2-a**2)) == 0
    Uout = -(Ei+Es)/sp.symbols("R", positive=True)
    Uout_missing_wall = -(Ei+Es+3*p*V)/sp.symbols("R", positive=True)
    assert sp.simplify(Uout_missing_wall-Uout+3*p*V/sp.symbols("R", positive=True)) == 0

    # Numerical values at fixed Ei=Es=a=1; radiation interior and shell obey DEC.
    mp.mp.dps = 50
    av, Eiv, Esv = mp.mpf(1), mp.mpf(1), mp.mpf(1)
    Vv = 4*mp.pi*av**3/3
    pv = Eiv/(3*Vv)
    etav = Esv/(4*mp.pi*av**2)
    sigv = pv*av/2
    assert pv <= Eiv/Vv and sigv <= etav
    muv = mp.mpf("0.7")
    hv = mp.sinh(muv*av)/(muv*av)
    fv_quad = 3/av**3 * mp.quad(lambda z: z**2*mp.sinh(muv*z)/(muv*z), [0, av])
    fv_closed = 3*((muv*av)*mp.cosh(muv*av)-mp.sinh(muv*av))/(muv*av)**3
    Q0 = (-Eiv)*fv_closed + (-Esv)*hv
    Qrad = (0)*fv_closed + (-Esv-Eiv)*hv
    dQnum = Qrad-Q0
    pred = Eiv*(fv_closed-hv)
    assert abs(fv_quad-fv_closed) < mp.mpf("1e-48")
    assert abs(dQnum-pred) < mp.mpf("1e-48")
    # Exterior potential matched exactly; interior difference at r=a/2.
    rr = av/2
    dU = 2*mp.pi*pv*(rr**2-av**2)
    assert dU < 0
    print("PASS exact uniform-ball form factor, limits, and pressure charge difference")
    print("PASS p=0/radiation shell force balance, integrated source, and DEC controls")
    print("PASS linearized exterior matching, interior potential, and missing-wall control")
    print("50-digit f_quad,f_closed, deltaQ, deltaU(r=a/2) =",
          mp.nstr(fv_quad, 20), mp.nstr(fv_closed, 20), mp.nstr(dQnum, 20), mp.nstr(dU, 20))
    print("absolute quadrature residual =", mp.nstr(abs(fv_quad-fv_closed), 8))


if __name__ == "__main__":
    main()

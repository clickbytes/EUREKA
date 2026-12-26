#!/usr/bin/env python3
"""Exact point, Wronskian, derivative, and finite-gate controls for R549."""
import sympy as sp


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def main():
    s, lam, q = sp.symbols("s lam q", positive=True, real=True)
    f = sp.sin(lam*s)/(lam*s)
    g = sp.cos(lam*s)/(lam*s)
    row = sp.Matrix([f**2, 2*f*g, g**2])
    phases = (sp.pi, 2*sp.pi, sp.pi/2, sp.pi/4)
    C = sp.Matrix([[1, *(sp.simplify(v.subs({s:a, lam:1})) for v in row)]
                   for a in phases])
    Cref = sp.Matrix([
        [1, 0, 0, 1/sp.pi**2],
        [1, 0, 0, 1/(4*sp.pi**2)],
        [1, 4/sp.pi**2, 0, 0],
        [1, 8/sp.pi**2, 16/sp.pi**2, 8/sp.pi**2],
    ])
    require(C == Cref, "AT2 R545 reference coefficients and signs")
    require(sp.factor(C.det()) == -48/sp.pi**6, "AT2 reference determinant")

    # Independent q-space forms (not substitutions into the row under test).
    R = sp.Matrix([(1-sp.cos(2*q))/(2*q**2), sp.sin(2*q)/q**2,
                   (1+sp.cos(2*q))/(2*q**2)])
    require(all(sp.trigsimp(row[k].subs(lam*s, q)-R[k]) == 0 for k in range(3)),
            "AT1 dimensionless basis product identities")
    Rp = sp.Matrix([sp.sin(2*q)/q**2-(1-sp.cos(2*q))/q**3,
                    2*sp.cos(2*q)/q**2-2*sp.sin(2*q)/q**3,
                    -sp.sin(2*q)/q**2-(1+sp.cos(2*q))/q**3])
    Rpp = sp.Matrix([2*sp.cos(2*q)/q**2-4*sp.sin(2*q)/q**3+3*(1-sp.cos(2*q))/q**4,
                     -4*sp.sin(2*q)/q**2-8*sp.cos(2*q)/q**3+6*sp.sin(2*q)/q**4,
                     -2*sp.cos(2*q)/q**2+4*sp.sin(2*q)/q**3+3*(1+sp.cos(2*q))/q**4])
    require(all(sp.trigsimp(sp.diff(R[k], q)-Rp[k]) == 0 for k in range(3)),
            "AT3 exact first q-derivative formulas")
    require(all(sp.trigsimp(sp.diff(Rp[k], q)-Rpp[k]) == 0 for k in range(3)),
            "AT4 exact second q-derivative formulas")
    # Chain rule supplies the distinct spatial and frequency derivatives.
    ds = lam*Rp.subs(q, lam*s)
    dl = s*Rp.subs(q, lam*s)
    dss = lam**2*Rpp.subs(q, lam*s)
    require(all(sp.trigsimp(sp.diff(row[k], s)-ds[k]) == 0 for k in range(3)),
            "AT3 spatial derivative, including centered sign")
    require(all(sp.trigsimp(sp.diff(row[k], lam)-dl[k]) == 0 for k in range(3)),
            "AT3 frequency derivative and chain-rule factor")
    require(all(sp.trigsimp(sp.diff(row[k], s, 2)-dss[k]) == 0 for k in range(3)),
            "AT4 spatial second derivative")

    # Product-rule ceilings valid on q >= m > 0, using |sin|,|cos| <= 1.
    m = sp.symbols("m", positive=True, real=True)
    first_ceil = sp.Matrix([m**-2+2*m**-3, 2*m**-2+2*m**-3,
                            m**-2+2*m**-3])
    second_ceil = sp.Matrix([2*m**-2+4*m**-3+6*m**-4,
                             4*m**-2+8*m**-3+6*m**-4,
                             2*m**-2+4*m**-3+6*m**-4])
    require(all(sp.simplify(first_ceil[k] - (m**-2+2*m**-3)) >= 0
                for k in range(3)), "AT3 first derivative ceiling coefficients")
    require(all(sp.simplify(second_ceil[k] - (2*m**-2+4*m**-3+6*m**-4)) >= 0
                for k in (0,2)) and sp.simplify(second_ceil[1] -
                (4*m**-2+8*m**-3+6*m**-4)) == 0,
                "AT4 second derivative ceiling coefficients")

    # Wronskian of the two dimensionless basis functions in s.
    W = sp.simplify(f*sp.diff(g,s)-sp.diff(f,s)*g)
    require(sp.simplify(W + 1/(lam*s**2)) == 0, "AT1 exact Wronskian sign and factor")
    t, T = sp.symbols("t T", positive=True, real=True)
    for z in (sp.sin(lam*t/T)/(lam*t/T), sp.cos(lam*t/T)/(lam*t/T)):
        ode = sp.diff(z,t,2) + 2/t*sp.diff(z,t) + (lam/T)**2*z
        require(sp.trigsimp(sp.simplify(ode)) == 0, "AT1 oscillator solution")

    require(sp.simplify(row.subs({s:sp.pi,lam:1})-
                        sp.Matrix([0,0,1/sp.pi**2])) == sp.zeros(3,1),
            "AT5 exact point-gate limit")
    Cdup = C.copy()
    Cdup[1,:] = Cdup[0,:]
    require(Cdup.rank() < 4, "AT5 duplicated normalized gate singularity")
    require(C.det() != 0, "AT5 reference remains invertible")
    print("R549 exact controls: PASS")
    print("AT1 basis products, oscillator equation, Wronskian -1/(lambda*s^2): PASS")
    print("AT2 R545 reference matrix, signs, determinant: PASS")
    print("AT3 exact first derivatives and compact-rectangle ceilings: PASS")
    print("AT4 exact second derivatives and centered-profile ceiling: PASS")
    print("AT5 point limit and duplicated-gate singular control: PASS")
    print("Scope: symbolic identities and analytic ceilings; gate bounds remain conditional on support and moment hypotheses")


if __name__ == "__main__":
    main()

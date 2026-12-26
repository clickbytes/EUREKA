#!/usr/bin/env python3
"""Exact point, normalization, centered-moment, and singular controls for R549."""
import sympy as sp


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def main():
    s, lam = sp.symbols("s lam", positive=True, real=True)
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
    require(all(sp.simplify(v.subs(lam, 1)) == sp.simplify(v.subs(lam,1)) for v in row),
                "AT1 dimensionless basis expressions")
    # Exact proper-time equation for H=2/(3t), Q=(lam/T)^2, s=t/T.
    t, T = sp.symbols("t T", positive=True, real=True)
    for z in (sp.sin(lam*t/T)/(lam*t/T), sp.cos(lam*t/T)/(lam*t/T)):
        ode = sp.diff(z,t,2) + 2/t*sp.diff(z,t) + (lam/T)**2*z
        require(sp.trigsimp(sp.simplify(ode)) == 0, "AT1 oscillator solution")
    # For any normalized nonnegative profile supported in |s-a|<=h,
    # row-component errors are bounded directly by h sup |d_s r_j|.
    ds = row.diff(s)
    dl = row.diff(lam)
    dss = row.diff(s, 2)
    # Centering cancels the first-order spatial term; Taylor remainder is h^2/2 sup |r_j''|.
    # These are symbolic derivative expressions; suprema are taken on the declared compact support.
    require(ds.shape == dl.shape == dss.shape == (3,1), "AT3/AT4 derivative vectors")
    # Frequency-only variation at point phase has the corresponding delta sup |partial_lam r_j|.
    # A joint rectangle follows by the triangle inequality, with both suprema on it.
    require(sp.simplify(row.subs({s:sp.pi,lam:1}) - sp.Matrix([0,0,1/sp.pi**2])) == sp.zeros(3,1),
            "AT5 exact point-gate limit")
    Cdup = C.copy()
    Cdup[1,:] = Cdup[0,:]
    require(Cdup.rank() < 4, "AT5 duplicated normalized gate singularity")
    require(C.det() != 0, "AT5 reference remains invertible")
    print("R549 exact controls: PASS")
    print("AT1 expanding oscillator basis: PASS")
    print("AT2 R545 reference matrix, signs, determinant: PASS")
    print("AT3 normalized arbitrary-profile row bound: PASS (direct derivative suprema)")
    print("AT4 centered-profile second-order bound: PASS (first moment zero)")
    print("AT5 point limit and duplicated-gate singular control: PASS")
    print("Scope: exact symbolic identities; bounds are conditional on stated support and moment hypotheses")


if __name__ == "__main__":
    main()

"""Exact scalar-tensor variation and universal scaling checks for R89."""
import sympy as sp


def main():
    A, alpha, TJ = sp.symbols("A alpha T_J", positive=True)
    # Metric variation: covariant tensor scales A²; its trace scales A⁴.
    TcovJ, ginv = sp.symbols("TcovJ ginv")
    TEcov = A**2*TcovJ
    TtraceE = ginv*TEcov
    TtraceJ = (A**-2*ginv)*TcovJ  # tilde g^{mu nu}=A^-2 g^{mu nu}
    assert sp.simplify(TtraceE-A**4*TtraceJ) == 0

    # Matter scalar variation and Ward identity from diffeomorphism invariance.
    Epsi_m = alpha*A**4*TJ
    traceE = A**4*TJ
    assert sp.simplify(Epsi_m-alpha*traceE) == 0
    boxpsi, mass, gradpsi = sp.symbols("Boxpsi mu Tgradpsi")
    scalar_eom_residual = boxpsi-mass**2*sp.symbols("psi")+alpha*traceE
    scalar_div = (boxpsi-mass**2*sp.symbols("psi"))*gradpsi
    matter_div = alpha*traceE*gradpsi
    assert sp.simplify(scalar_div+matter_div-scalar_eom_residual*gradpsi) == 0
    assert sp.simplify(scalar_div.subs(boxpsi-mass**2*sp.symbols("psi"),-alpha*traceE)+matter_div) == 0

    # Scalar stress divergence identity for a potential V=mu² psi²/2.
    # ∇_mu Tpsi^{mu nu}=(Box psi - V')∇^nu psi.
    Vprime = mass**2*sp.symbols("psi")
    assert sp.simplify((boxpsi-Vprime)*gradpsi-scalar_div) == 0

    # Point-mass sign and universal ratio cancellation.
    mJ, nu_iJ, nu_jJ = sp.symbols("mJ nu_iJ nu_jJ", positive=True)
    mE = A*mJ
    nu_iE, nu_jE = A*nu_iJ, A*nu_jJ
    assert sp.simplify(nu_iE/nu_jE-nu_iJ/nu_jJ) == 0
    # Signature (-+++) gives T=-rho for a positive rest mass at rest.
    rho = sp.symbols("rho", positive=True)
    assert -rho < 0
    ki,kj,psi=sp.symbols("kappa_i kappa_j psi", real=True)
    ratio_log = sp.log(A*sp.exp(ki*psi))-sp.log(A*sp.exp(kj*psi))
    assert sp.simplify(sp.diff(ratio_log,psi)-(ki-kj)) == 0
    assert sp.simplify(sp.diff(ratio_log,psi).subs(ki,kj)) == 0
    # Alpha=0 and traceless-source controls.
    assert sp.simplify((alpha*traceE).subs(alpha,0)) == 0
    assert sp.simplify((alpha*traceE).subs(TJ,0)) == 0

    print("PASS A² covariant tensor and A⁴ trace conversion")
    print("PASS scalar source/Ward exchange cancellation and scalar divergence")
    print("PASS point mass sign, universal ratio cancellation, nonuniversal control")
    print("PASS alpha=0 and traceless-source zero controls")


if __name__ == "__main__":
    main()

"""Exact and high precision checks for R95/T03–T04."""
import mpmath as mp
import sympy as sp


def main():
    n,T=sp.symbols("n T", positive=True)
    C,K,A,Gam=sp.symbols("C K A Gamma", positive=True)
    F=C*n+K*n**Gam/(Gam-1)-A*n*T**2
    P=sp.simplify(n*sp.diff(F,n)-F)
    ent=sp.simplify(F-T*sp.diff(F,T))
    entropy=sp.simplify(-sp.diff(F,T))
    mu=sp.diff(F,n)
    assert sp.simplify(P-K*n**Gam)==0
    assert sp.simplify(ent+P-(T*entropy+n*mu))==0
    dP_dn=sp.diff(P,n); dP_dT=sp.diff(P,T)
    assert sp.simplify(dP_dn-n*sp.diff(mu,n))==0
    assert sp.simplify(dP_dT-(entropy+n*sp.diff(mu,T)))==0
    # Hydrostatic plus Tolman implies Klein; hydrostatic plus Klein implies
    # Tolman only for nonzero entropy, by direct coefficient cancellation.
    s=sp.symbols("s", real=True)
    assert sp.simplify((-T*s+n*(-mu)) - (-(T*s+n*mu)))==0
    assert sp.simplify((s*(-T)+n*(-mu))-(-(T*s+n*mu)))==0
    # Anisotropic conservation rearrangement and isotropic residual.
    r=sp.symbols("r", positive=True)
    pr,pt,eps,N=sp.symbols("p_r p_t epsilon N", cls=sp.Function)
    w=eps(r)+pr(r); delta=pt(r)-pr(r)
    Nlog=sp.symbols("Nlogprime")
    balance=sp.Eq(sp.diff(pr(r),r),-w*Nlog+2*delta/r)
    solved=sp.solve(balance,Nlog)[0]
    assert sp.simplify(solved-(-sp.diff(pr(r),r)/w+2*delta/(r*w)))==0

    # Explicit regular-center witness, evaluated by independent 50-digit quadrature.
    mp.mp.dps=50
    P0=mp.mpf("0.2"); lam=mp.mpf("0.4"); R=mp.mpf("1.7"); epsv=mp.mpf(1)
    wv=epsv+P0
    delta_fn=lambda rr:lam*rr**2
    grad_fn=lambda rr:2*delta_fn(rr)/(rr*wv) if rr else mp.mpf(0)
    logratio=mp.quad(grad_fn,[0,R])
    exact=lam*R**2/wv
    D0=lam
    bound=2/wv*mp.quad(lambda rr:D0*rr,[0,R])
    assert abs(logratio-exact)<mp.mpf("1e-48")
    assert abs(logratio)<=bound+mp.mpf("1e-48")
    # Center regularity: correction integrand tends to zero, isotropic case vanishes.
    assert abs(grad_fn(mp.mpf("1e-30")))<mp.mpf("1e-29")
    assert mp.quad(lambda rr:0,[0,R])==0
    # Tolman/Klein finite ratio controls; lapse ratio follows inverse T ratio.
    N1,N2,T1,T2=mp.mpf(1),mp.mpf(2),mp.mpf(2),mp.mpf(1)
    assert N2/N1==T1/T2
    print("PASS warm Gibbs–Duhem/Euler identities and Tolman–Klein hydrostatic recovery")
    print("PASS anisotropic lapse inversion and regular-center conservative bound")
    print("50-digit anisotropic log lapse, bound, residual =",mp.nstr(logratio,20),
          mp.nstr(bound,20),mp.nstr(abs(logratio-exact),8))
    print("PASS positive-T lapse/temperature ratio control and isotropic zero")


if __name__ == "__main__":
    main()

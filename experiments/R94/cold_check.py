"""Exact and high precision checks for R94/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    n,Npart,V,C,K,Gamma,nref=sp.symbols("n Npart V C K Gamma nref", positive=True)
    eps=sp.Function("eps")(n)
    E=eps.subs(n,Npart/V)*V
    P=-sp.diff(E,V).subs(Npart,n*V)
    assert sp.simplify(P-(n*sp.diff(eps,n)-eps))==0
    # General integral solution and pressure-null C n term.
    integ=sp.Function("I")(n)
    epssol=n*(C+integ)
    assert sp.simplify((n*sp.diff(epssol,n)-epssol)-n**2*sp.diff(integ,n))==0
    assert sp.simplify((n*sp.diff(epssol,n)-epssol).diff(C))==0
    assert sp.simplify(sp.diff(epssol,n).diff(C)-1)==0

    # Polytrope and logarithmic cases.
    npoly=C*n+K*n**Gamma/(Gamma-1)
    ppoly=K*n**Gamma
    assert sp.simplify(n*sp.diff(npoly,n)-npoly-ppoly)==0
    mu_poly=sp.simplify(sp.diff(npoly,n))
    assert sp.simplify(mu_poly-(C+K*Gamma*n**(Gamma-1)/(Gamma-1)))==0
    nlog=n*(C+K*sp.log(n/nref))
    assert sp.simplify(n*sp.diff(nlog,n)-nlog-K*n)==0
    assert sp.simplify(sp.diff(nlog,n)-(C+K*(1+sp.log(n/nref))))==0
    shift=sp.symbols("shift")
    assert sp.simplify((C*n).subs(C,C+shift)-(C*n)-shift*n)==0

    # Klein ratio inverse and conditioning derivative.
    q1,q2,lam=sp.symbols("q1 q2 lambda", real=True)
    Csolve=(lam*q2-q1)/(1-lam)
    assert sp.simplify((Csolve+q1)-lam*(Csolve+q2))==0
    assert sp.simplify(sp.diff(Csolve,lam)-(q2-q1)/(1-lam)**2)==0
    # Equal-density / equal-q: lambda must be 1 for any positive chemical potential.
    assert sp.simplify((C+q1)-lam*(C+q1)).subs(lam,1)==0

    # Independent 50-digit quadrature for Gamma=4/3, K=2, n*=1.
    mp.mp.dps=50
    kv=mp.mpf(2); gv=mp.mpf(4)/3; ctrue=mp.mpf(3)
    n1,n2=mp.mpf(1),mp.mpf(2)
    qfun=lambda x: mp.quad(lambda s:kv*s**gv/s**2,[1,x])+kv*x**(gv-1)
    qclosed=lambda x:kv*(gv*x**(gv-1)-1)/(gv-1)
    q1v,q2v=qfun(n1),qfun(n2)
    assert abs(q1v-qclosed(n1))<mp.mpf("1e-48")
    assert abs(q2v-qclosed(n2))<mp.mpf("1e-48")
    muv1,muv2=ctrue+q1v,ctrue+q2v
    lamv=muv1/muv2
    crecovered=(lamv*q2v-q1v)/(1-lamv)
    assert abs(crecovered-ctrue)<mp.mpf("1e-45")
    # Ratio perturbation conditioning as lambda approaches one.
    epslam=mp.mpf("1e-8")
    near_est=abs(q2v-q1v)*epslam/(1-lamv)**2
    nearlam=mp.mpf("0.999")
    dcdlam=(q2v-q1v)/(1-nearlam)**2
    assert abs(dcdlam)>abs((q2v-q1v)/(1-lamv)**2)
    # Equal lapse with unequal q is inconsistent for any C.
    residual_equal_lapse=(ctrue+q1v)-(ctrue+q2v)
    assert residual_equal_lapse!=0
    print("PASS fixed-N pressure identity, null Cn shift, polytrope and Gamma=1")
    print("PASS exact Klein/R74 inverse, degeneracies and ratio-error conditioning")
    print("50-digit q1,q2,lambda,C recovered =",mp.nstr(q1v,18),mp.nstr(q2v,18),
          mp.nstr(lamv,18),mp.nstr(crecovered,18))
    print("dC/dlambda at lambda=.999 =",mp.nstr(dcdlam,12))


if __name__ == "__main__":
    main()

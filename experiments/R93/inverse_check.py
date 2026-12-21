"""Exact and high precision checks for R93/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    z,beta=sp.symbols("z beta", real=True)
    froot=sp.sqrt(1+z**2)
    groot=sp.sqrt(1-beta**2)
    flog=1+sp.log(sp.cosh(z))
    glog=1-sp.log(1-beta**2)/2-beta*sp.atanh(beta)
    assert sp.simplify(sp.diff(groot,beta)+z.subs(z,beta/sp.sqrt(1-beta**2)))==0
    assert sp.simplify(sp.diff(glog,beta)+sp.atanh(beta))==0
    assert sp.simplify(sp.diff(glog,beta,2)+1/(1-beta**2))==0
    assert sp.limit(glog,beta,0)==1 and sp.diff(glog,beta).subs(beta,0)==0
    assert sp.limit(sp.diff(glog,beta,2),beta,0)==-1
    # Dual stationary points and recovered values; use squared equality for roots.
    broot=z/sp.sqrt(1+z**2)
    assert sp.simplify((sp.diff(groot,beta).subs(beta,broot)+z))==0
    assert sp.simplify((broot*z+groot.subs(beta,broot))**2-(1+z**2))==0
    blog=sp.tanh(z)
    assert sp.simplify(sp.tanh(sp.atanh(beta))-beta)==0
    assert sp.simplify(sp.diff(groot,beta,2)+1/(1-beta**2)**sp.Rational(3,2))==0

    # Sensor lower support bound is below exact f by the dual definition.
    bj=[sp.Rational(-1,2),sp.Integer(0),sp.Rational(1,2)]
    # Verify at a representative z exactly by checking each sampled line.
    zv=sp.Rational(3,5)
    lo_val=max([sp.simplify(bb*zv+groot.subs(beta,bb)) for bb in bj])
    exact_val=sp.sqrt(1+zv**2)
    assert sp.N(lo_val) < sp.N(exact_val)

    # Explicit two-model sparse counterexample at beta=0 and z=1.
    assert groot.subs(beta,0)==1 and glog.subs(beta,0)==1
    assert sp.simplify(sp.sqrt(2)-(1+sp.log(sp.cosh(1)))) != 0
    assert sp.N(sp.sqrt(2)) != sp.N(1+sp.log(sp.cosh(1)))

    # Compact Lipschitz upper bound, with exact finite max over endpoints.
    mp.mp.dps=50
    bm=mp.mpf("0.8"); L=bm/mp.sqrt(1-bm**2); zz=mp.mpf("0.3")
    sensors=[mp.mpf("-0.4"),mp.mpf("0"),mp.mpf("0.4")]
    us=[mp.sqrt(1-s*s) for s in sensors]
    ub=min(uj+max(bm*zz+L*abs(bm-sj),-bm*zz+L*abs(-bm-sj))
           for sj,uj in zip(sensors,us))
    lb=max(sj*zz+uj for sj,uj in zip(sensors,us))
    exact=mp.sqrt(1+zz**2)
    assert lb<=exact<=ub
    # At z=2 the full root maximizer lies outside [-.8,.8].
    zoutside=mp.mpf(2)
    beta_star=zoutside/mp.sqrt(1+zoutside**2)
    assert beta_star>bm
    restricted= bm*zoutside+mp.sqrt(1-bm**2)
    full=mp.sqrt(1+zoutside**2)
    assert restricted<full
    # Verify both dual transforms at an interior value independently.
    znum=mp.mpf("0.6")
    betar=znum/mp.sqrt(1+znum**2)
    gr=mp.sqrt(1-betar**2)
    dualroot=betar*znum+gr
    betal=mp.tanh(znum)
    gl=1-mp.log(1-betal**2)/2-betal*mp.atanh(betal)
    duallog=betal*znum+gl
    errroot=abs(dualroot-mp.sqrt(1+znum**2))
    errlog=abs(duallog-(1+mp.log(mp.cosh(znum))))
    assert max(errroot,errlog)<mp.mpf("1e-48")
    print("PASS sign-correct dual, root/logcosh inversion, concavity and normalization")
    print("PASS finite sensor lower/upper enclosure and sparse-model counterexample")
    print("PASS compact-domain boundary control: beta*(z=2)=",mp.nstr(beta_star,15),
          "restricted/full=",mp.nstr(restricted,15),mp.nstr(full,15))
    print("50-digit z=.3 lower/exact/upper =",mp.nstr(lb,18),mp.nstr(exact,18),mp.nstr(ub,18))
    print("50-digit dual errors root/logcosh =",mp.nstr(errroot,8),mp.nstr(errlog,8))


if __name__ == "__main__":
    main()

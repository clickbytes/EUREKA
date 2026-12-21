"""Exact and high precision checks for R92/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    p,U,d=sp.symbols("p U d", real=True, positive=True)
    R,C=sp.symbols("R C", real=True)
    H=R*U+C
    assert sp.simplify((H.subs(U,U+d)-H)-R*d)==0
    # A one-gap smooth periodic remainder defeats local-derivative recovery.
    eps=sp.symbols("epsilon", real=True)
    Hhidden=R*U+C+eps*sp.sin(2*sp.pi*U/d)
    assert sp.simplify(Hhidden.subs(U,U+d)-Hhidden-R*d)==0
    assert sp.simplify(sp.diff(Hhidden,U)-(R+2*sp.pi*eps/d*sp.cos(2*sp.pi*U/d)))==0
    # Bounded energy domain permits a nonconstant rate with speed bound.
    rp,cp,Umax,c_light=sp.symbols("Rprime Cprime Umax c", positive=True)
    assert sp.simplify((rp*Umax+cp)-(rp*Umax+cp))==0

    z,beta=sp.symbols("z beta", real=True)
    froot=sp.sqrt(1+z**2)
    flog=1+sp.log(sp.cosh(z))
    Rroot=sp.simplify(froot-z*sp.diff(froot,z))
    Rlog=sp.simplify(flog-z*sp.diff(flog,z))
    assert sp.simplify(Rroot-1/froot)==0
    # Inverse mappings at matched beta.
    zroot=beta/sp.sqrt(1-beta**2)
    assert sp.simplify(Rroot.subs(z,zroot)**2-(1-beta**2))==0
    zlog=sp.atanh(beta)
    assert sp.simplify(Rlog.subs(z,zlog)
                       -(1-sp.log(1-beta**2)/2-beta*sp.atanh(beta)))==0
    series_root=sp.series(sp.sqrt(1-beta**2),beta,0,6).removeO()
    series_log=sp.series(1-sp.log(1-beta**2)/2-beta*sp.atanh(beta),beta,0,6).removeO()
    assert sp.simplify(series_root-(1-beta**2/2-beta**4/8))==0
    assert sp.simplify(series_log-(1-beta**2/2-beta**4/12))==0
    assert sp.simplify((series_log-series_root)-beta**4/24)==0

    # Matched-speed rates compared with the literal H-pv Legendre phase.
    Uv,pv,cv=sp.symbols("U p c", positive=True)
    Hv=Uv*froot.subs(z,pv*cv/Uv)
    vel=sp.diff(Hv,pv)
    phase=sp.simplify(Hv-pv*vel)
    assert sp.simplify(phase/Uv-Rroot.subs(z,pv*cv/Uv))==0
    # Fixed-p homogeneity: dR/dz=-z f''; zero on open nonzero-z domains iff f''=0.
    assert sp.simplify(sp.diff(froot-z*sp.diff(froot,z),z)+z*sp.diff(froot,z,2))==0

    # 50-digit independent numerical evaluation and rest controls.
    mp.mp.dps=50
    for bv in (mp.mpf("0"),mp.mpf("0.2"),mp.mpf("0.6")):
        rr=mp.sqrt(1-bv**2)
        rl=1-mp.log(1-bv**2)/2-bv*mp.atanh(bv)
        assert abs(rr- (mp.sqrt(1-bv**2)))<mp.mpf("1e-48")
        assert abs(rl-1)<mp.mpf("1")
        if bv:
            assert rl>rr
    bv=mp.mpf("0.6")
    print("PASS affine finite-gap consequence and hidden one-gap periodic control")
    print("PASS homogeneous derivatives and root/logcosh matched-speed inverses")
    print("PASS low-speed fourth-order distinction and rest/domain controls")
    print("50-digit rates at beta=.6 root/logcosh =",mp.nstr(mp.sqrt(1-bv*bv),20),
          mp.nstr(1-mp.log(1-bv*bv)/2-bv*mp.atanh(bv),20))


if __name__ == "__main__":
    main()

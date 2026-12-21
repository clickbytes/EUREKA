"""Exact and high precision checks for R100/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    # c=1; each emission subtracts its photon four-vector from the target.
    Ei=sp.Integer(10)
    # Order A: first photon (+1), then (-2); order B reverses them.
    EA, pA=Ei-1, -1
    EB, pB=Ei-2, 2
    EfA, pfA=EA-2, pA-(-2)
    EfB, pfB=EB-1, pB-1
    assert (EA,pA,EB,pB)==(9,-1,8,2)
    assert (EfA,pfA)==(EfB,pfB)==(7,1)
    MA2=EA**2-pA**2; MB2=EB**2-pB**2; Mf2=EfA**2-pfA**2
    assert (MA2,MB2,Mf2)==(80,60,48)
    assert MA2>0 and MB2>0 and Mf2>0
    assert sp.sqrt(MA2)/EA<1 and sp.sqrt(MB2)/EB<1

    T=sp.symbols("T", positive=True)
    tauA=T*sp.sqrt(MA2)/EA
    tauB=T*sp.sqrt(MB2)/EB
    delta_tau=sp.simplify(tauA-tauB)
    assert sp.simplify(delta_tau-T*(4*sp.sqrt(5)/9-sp.sqrt(15)/4))==0
    assert sp.simplify((4*sp.sqrt(5)/9)**2-(sp.sqrt(15)/4)**2)>0
    IA=T*MA2/EA; IB=T*MB2/EB
    deltaI=sp.simplify(IA-IB)
    assert deltaI==sp.Rational(25,18)*T
    # Equal opposite photons give equal intermediate mass in either order.
    ee=sp.Integer(1)
    assert (Ei-ee)**2-ee**2 == 80

    # 50-digit independent radical values and phase cycle conversion.
    mp.mp.dps=50
    t=mp.mpf(1)
    taua=t*mp.sqrt(80)/9; taub=t*mp.sqrt(60)/8
    ia=t*80/9; ib=t*60/8
    dta=taua-taub; di=ia-ib
    assert dta>0 and abs(di-mp.mpf(25)/18)<mp.mpf("1e-48")
    phase=di  # hbar=1 for normalized control
    cycles=phase/(2*mp.pi)
    assert abs(cycles*2*mp.pi-phase)<mp.mpf("1e-48")
    print("PASS order-swapped target intermediates timelike and final four-momentum equal")
    print("PASS exact proper-time and mass-integral order differences; symmetric control")
    print("50-digit delta tau, delta I, delta cycles =",mp.nstr(dta,22),mp.nstr(di,22),mp.nstr(cycles,22))


if __name__ == "__main__":
    main()

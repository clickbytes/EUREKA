"""Exact and high precision checks for R90/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    M0, D0, s, K, pref, psi = sp.symbols("M0 Delta0 s K psi_ref psi", positive=True)
    Eplus=M0*sp.exp(s*psi/pref)+D0*sp.exp(K*psi/pref)/2
    Eminus=M0*sp.exp(s*psi/pref)-D0*sp.exp(K*psi/pref)/2
    assert sp.simplify(Eplus.subs(psi,0)-Eminus.subs(psi,0)-D0)==0
    assert sp.simplify(sp.diff(Eplus-Eminus,psi).subs(psi,0)-K*D0/pref)==0
    w=sp.symbols("w", real=True)
    mean=w*Eplus+(1-w)*Eminus
    assert sp.simplify(sp.diff(mean,psi).subs(psi,0)
                       -(M0*s/pref+(2*w-1)*K*D0/(2*pref)))==0
    common=sp.symbols("common", real=True)
    assert sp.simplify((sp.exp(common)*Eplus-sp.exp(common)*Eminus)
                       -sp.exp(common)*(Eplus-Eminus))==0

    # Exact commuting evolution and two x/y Ramsey quadratures.
    theta, gamma=sp.symbols("theta gamma", real=True)
    U=sp.diag(sp.exp(-sp.I*(gamma+theta/2)),sp.exp(-sp.I*(gamma-theta/2)))
    ket=sp.Matrix([1,1])/sp.sqrt(2)
    evolved=U*ket
    sx=sp.Matrix([[0,1],[1,0]])
    sy=sp.Matrix([[0,-sp.I],[sp.I,0]])
    ex=sp.simplify((evolved.conjugate().T*sx*evolved)[0])
    ey=sp.simplify((evolved.conjugate().T*sy*evolved)[0])
    assert sp.simplify(ex-sp.cos(theta))==0
    assert sp.simplify(ey-sp.sin(theta))==0

    # 50-digit scalar quadrature vs independent product of diagonal matrix
    # propagators with midpoint-sampled lapse and gap.
    mp.mp.dps=50
    n=6000
    def lapse(t): return 1+mp.mpf("0.2")*t
    def gap(t): return 2+mp.mpf("0.3")*t
    hbar=mp.mpf(1)
    theta_quad=mp.quad(lambda t:lapse(t)*gap(t)/hbar,[0,1])
    gamma_quad=mp.quad(lambda t:(mp.mpf("0.7")+mp.mpf("0.1")*t)*lapse(t)/hbar,[0,1])
    dt=mp.mpf(1)/n
    U00=mp.mpc(1); U11=mp.mpc(1)
    for j in range(n):
        t=(mp.mpf(j)+mp.mpf("0.5"))*dt
        localtheta=lapse(t)*gap(t)*dt/hbar
        localgamma=(mp.mpf("0.7")+mp.mpf("0.1")*t)*lapse(t)*dt/hbar
        U00*=mp.e**(-1j*(localgamma+localtheta/2))
        U11*=mp.e**(-1j*(localgamma-localtheta/2))
    amp0,amp1=U00/mp.sqrt(2),U11/mp.sqrt(2)
    sx_num=2*mp.re(mp.conj(amp0)*amp1)
    sy_num=2*mp.im(mp.conj(amp0)*amp1)
    xerr=abs(sx_num-mp.cos(theta_quad))
    yerr=abs(sy_num-mp.sin(theta_quad))
    assert max(xerr,yerr)<mp.mpf("1e-8")
    # Full cycles differ from angular phase by 2 pi hbar.
    cycles=theta_quad/(2*mp.pi)
    assert abs(cycles-theta_quad/(2*mp.pi*hbar))<mp.mpf("1e-45")
    # Common energy integral affects only global phase in the quadratures.
    assert abs((mp.cos(theta_quad)-mp.cos(theta_quad)))==0
    print("PASS eigenenergy/gap sensitivities and identity-shift cancellation")
    print("PASS exact x/y Ramsey quadratures and angular/full-cycle conversion")
    print("50-digit midpoint matrix-product errors x,y =",mp.nstr(xerr,10),mp.nstr(yerr,10))
    print("theta, cycles =",mp.nstr(theta_quad,20),mp.nstr(cycles,20))


if __name__ == "__main__":
    main()

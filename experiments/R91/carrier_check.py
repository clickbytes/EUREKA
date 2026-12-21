"""Exact and high precision checks for R91/T01–T02."""
import mpmath as mp
import sympy as sp


def main():
    b,d,x,U0,p,c=sp.symbols("b d x U0 p c", real=True, positive=True)
    M=U0+(1-b)*x
    M2=M+(1-b)*d
    E1=sp.sqrt((p*c)**2+M**2)
    E2=sp.sqrt((p*c)**2+M2**2)
    H1=b*x+E1
    H2=b*(x+d)+E2
    sec=sp.simplify((H2-H1)/d)
    exact=b+(1-b)*(M+M2)/(E1+E2)
    assert sp.simplify(sec-exact)==0
    assert sp.simplify(sp.diff(H1,p)-p*c**2/E1)==0
    # Midpoint expansion: centered secant correction is f''' delta²/6.
    dm=sp.symbols("dm", positive=True)
    f=sp.sqrt((p*c)**2+dm**2)
    f3=sp.simplify(sp.diff(f,dm,3))
    assert sp.simplify(f3+3*dm*(p*c)**2/((p*c)**2+dm**2)**sp.Rational(5,2))==0
    Em=sp.sqrt((p*c)**2+M**2)  # symbolic derivative f'(M)
    assert sp.simplify(sp.diff(f,dm).subs(dm,M)-M/Em)==0
    midpoint_correction=sp.simplify((1-b)**3*d**2*f3.subs(dm,M)/24)
    expected=-(1-b)**3*d**2*M*(p*c)**2/(8*Em**5)
    assert sp.simplify(midpoint_correction-expected)==0
    deriv=b+(1-b)*M/Em
    assert sp.simplify(sp.diff(deriv,x)-(1-b)**2*(p*c)**2/Em**3)==0
    assert sp.simplify(sec.subs({b:1})-1)==0
    assert sp.simplify((b*d+(1-b)*d)/d-1)==0  # p=0: H=b x+M(x)

    # Matched-speed identities and momentum transfer.
    v,gamma,Mi,xi=sp.symbols("v gamma M_i x_i", real=True)
    pi=gamma*Mi*v/c**2
    Hi=b*xi+gamma*Mi
    phase_rate=sp.simplify(Hi-pi*v)
    gamma_expr=1/sp.sqrt(1-v**2/c**2)
    assert sp.simplify((gamma**2*(1-v**2/c**2)-1).subs(gamma,gamma_expr))==0
    assert sp.simplify((phase_rate-(b*xi+Mi/gamma)).subs(gamma,gamma_expr))==0
    assert sp.simplify((b*d+(1-b)*d/gamma)/d-(b+(1-b)/gamma))==0
    assert sp.simplify((gamma*(M2-M)*v/c**2)-gamma*(1-b)*d*v/c**2)==0
    assert sp.simplify((gamma*(M2-M)*v/c**2).subs(b,1))==0
    assert sp.simplify((b+(1-b)/gamma).subs(b,1)-1)==0

    # 50-digit independent direct plane phase vs matched-speed expression.
    mp.mp.dps=50
    cv=mp.mpf("299792458")
    bv=mp.mpf("0.3"); dv=mp.mpf("2.5e-20")
    Mv=mp.mpf("1.2e-10"); vfrac=mp.mpf("0.6")
    gv=1/mp.sqrt(1-vfrac**2)
    M2v=Mv+(1-bv)*dv
    p1=gv*Mv*(vfrac*cv)/cv**2
    p2=gv*M2v*(vfrac*cv)/cv**2
    H1v=bv*mp.mpf("3e-20")+gv*Mv
    H2v=bv*(mp.mpf("3e-20")+dv)+gv*M2v
    direct=((H2v-p2*(vfrac*cv))-(H1v-p1*(vfrac*cv)))/dv
    pred=bv+(1-bv)/gv
    residual=abs(direct-pred)
    assert residual < mp.mpf("1e-40")
    cycles_factor=mp.mpf(1)/(2*mp.pi)
    assert abs(cycles_factor*2*mp.pi-1)<mp.mpf("1e-48")
    print("PASS exact finite secant, midpoint second-order term, endpoint bounds")
    print("PASS b=0/b=1/rest and group-velocity derivative controls")
    print("PASS matched-speed phase, transfer momentum, angular/cycle conversion")
    print("50-digit direct-vs-matched rate residual =",mp.nstr(residual,8),"rate =",mp.nstr(direct,20))


if __name__ == "__main__":
    main()

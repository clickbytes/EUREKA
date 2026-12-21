"""Exact and 50-digit controls for R81 finite FLRW and closed-dust averages."""
import mpmath as mp
import sympy as sp
mp.mp.dps=50

def finite_flat(Om,Ol,H0,tf,ti=mp.mpf(0)):
    k=mp.mpf(3)/2*H0*mp.sqrt(Ol)
    A=(Om/Ol)**(mp.mpf(1)/3)
    def integ(t): return A**3*(mp.sinh(k*t))**2
    I=A**3*((mp.sinh(2*k*tf)-mp.sinh(2*k*ti))/(4*k)-(tf-ti)/2)
    return -(tf-ti)/I, I, A, k

def main():
    # Exact scale-factor integral and full cycloid moments.
    a,Om,Ol,k,t=sp.symbols('a Om Ol k t', positive=True)
    # a^3 proportional to sinh^2(k t).
    assert sp.simplify(sp.integrate(sp.sinh(k*t)**2,t)-(sp.sinh(2*k*t)/(4*k)-t/2))==0
    eta=sp.symbols('eta', real=True)
    J=sp.integrate((1-sp.cos(eta))**4,(eta,0,2*sp.pi))
    assert sp.simplify(J-sp.Rational(35,4)*sp.pi)==0
    # Flat dust+Lambda finite comoving-cell average; T=-rho_m0 c^2/a^3.
    Omv,Olv=mp.mpf('.315'),mp.mpf('.685')
    H0=mp.mpf('67.4e3')/mp.mpf('3.0857e22')
    kap=mp.mpf(3)/2*H0*mp.sqrt(Olv)
    t0=mp.asinh(mp.sqrt(Olv/Omv))/kap
    av,I,A,_=finite_flat(Omv,Olv,H0,t0)
    kappaGR=8*mp.pi*mp.mpf('6.67430e-11')/mp.mpf('299792458')**4
    rho0=mp.mpf('3')*H0**2*Omv/(8*mp.pi*mp.mpf('6.67430e-11'))
    Tbar=av*rho0*mp.mpf('299792458')**2
    assert Tbar<0 and abs(I-mp.quad(lambda tt:A**3*mp.sinh(kap*tt)**2,[0,t0]))<mp.mpf('1e-40')*I
    # Finite early cutoff and future expanding limit both have negative, integrable averages.
    avcut,_,_,_=finite_flat(Omv,Olv,H0,t0,mp.mpf('.2')*t0)
    avfuture,Ifuture,_,_=finite_flat(Omv,Olv,H0,100/kap)
    assert avcut<0 and avfuture<0 and abs(avfuture)<abs(av)
    LamO5=kappaGR*Tbar/4
    assert LamO5<0
    # Closed dust cycloid: average T=-64/35 rho_max c^2; infer negative O5 Lambda.
    G=mp.mpf('6.67430e-11'); c=mp.mpf('299792458'); Acy=mp.mpf('2e10')
    rhomax=3*c*c/(32*mp.pi*G*Acy*Acy)
    Tclosed=-mp.mpf(64)/35*rhomax*c*c
    Lamclosed=8*mp.pi*G/c**4*Tclosed/4
    Lamclosed_exact=-mp.mpf(12)/(35*Acy*Acy)
    assert abs(Lamclosed-Lamclosed_exact)<mp.mpf('1e-45')*abs(Lamclosed_exact)
    assert Tclosed<0 and Lamclosed<0
    # Direct 50-digit quadrature over the cycloid agrees with the exact ratio.
    # rho(eta)=rho_max*[2/(1-cos eta)]^3; the a^3 weight cancels
    # this density factor, leaving one (1-cos eta) from dt/deta.
    num=mp.quad(lambda et:-rhomax*c*c*8*Acy**3*(Acy/c)*(1-mp.cos(et)),[0,2*mp.pi])
    # The denominator is a^3 dt/deta = A^4/c*(1-cos)^4.
    den= Acy**4/c*mp.mpf(35)*mp.pi/4
    assert abs(num/den-Tclosed)<mp.mpf('1e-45')*abs(Tclosed)
    print('PASS finite comoving dust+Lambda trace average and cutoffs')
    print('PASS closed cycloid exact full-history trace average')
    print('flat H0t0,I*H0,Tbar[Pa],Lambda_O5[m^-2] =',mp.nstr(H0*t0,18),mp.nstr(I*H0,18),mp.nstr(Tbar,12),mp.nstr(LamO5,12))
    print('future H0*average ratio =',mp.nstr(H0*avfuture,12),' cutoff average ratio =',mp.nstr(avcut/av,12))
    print('cycloid rho_max[kg/m3],Tbar[Pa],Lambda_O5[m^-2] =',mp.nstr(rhomax,12),mp.nstr(Tclosed,12),mp.nstr(Lamclosed,12))

if __name__=='__main__':main()

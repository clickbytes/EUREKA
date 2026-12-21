"""50-digit controls for R70/T03-T04."""
import mpmath as mp
mp.mp.dps=50

def trace_fraction(u):
    A=mp.sqrt(1-u)
    q=mp.sqrt(u)
    Is=(mp.asin(q)-q*A)/(2*q**3)
    return -2+9*A*Is

def trace_integral(u):
    A=mp.sqrt(1-u)
    J=mp.quad(lambda x:x*x*(1-A/mp.sqrt(1-u*x*x)),[0,1])
    return 1-9*J

def central_pressure_ratio(u):
    A=mp.sqrt(1-u)
    return (1-A)/(3*A-1)

def main():
    tol=mp.mpf('1e-40')
    for u in [mp.mpf('.1'),mp.mpf('.5'),mp.mpf('.75'),mp.mpf('.8')]:
        assert abs(trace_fraction(u)-trace_integral(u))<tol
    # Weak-field coefficients from high-precision residual limits.
    u=mp.mpf('1e-5')
    coeff1=(trace_fraction(u)-1)/u
    coeff2=(trace_fraction(u)-1+mp.mpf(3)*u/5)/u**2
    assert abs(coeff1+mp.mpf(3)/5)<mp.mpf('1e-4')
    assert abs(coeff2+mp.mpf(12)/35)<mp.mpf('1e-3')
    # DEC endpoint u=3/4 is positive; root lies outside DEC, before Buchdahl.
    assert central_pressure_ratio(mp.mpf('.75'))==1
    assert trace_fraction(mp.mpf('.75'))>0 and trace_fraction(mp.mpf(8)/9)<0
    lo,hi=mp.mpf('.75'),mp.mpf(8)/9
    for _ in range(180):
        mid=(lo+hi)/2
        if trace_fraction(mid)>0: lo=mid
        else: hi=mid
    root=(lo+hi)/2
    assert abs(trace_fraction(root))<mp.mpf('1e-45')
    # D3-001: universal conformal change leaves each cycle integral invariant.
    nu,dtau,Omega=mp.mpf('7'),mp.mpf('.3'),mp.mpf('2.4')
    cycles=nu*dtau
    cycles_tilde=(nu/Omega)*(Omega*dtau)
    assert cycles==cycles_tilde
    # Nonuniversal species scaling creates a dimensionless relative-rate change.
    N1,N2=mp.mpf('.8'),mp.mpf('.6')
    betaA,betaB=mp.mpf('.1'),mp.mpf('-.2')
    double_ratio=(N1/N2)**(betaA-betaB)
    assert double_ratio>1
    # No lapse (N=1) removes the proposed anomalous discrepancy.
    assert mp.mpf(1)**(betaA-betaB)==1
    print('PASS exact trace integral and analytic form')
    print('PASS weak-field limit and DEC/sign bracket')
    print('PASS universal conformal cycle invariance')
    print('PASS conditional nonuniversal rate discrepancy')
    print('trace fraction u=.75 =',mp.nstr(trace_fraction(mp.mpf('.75')),40))
    print('trace fraction u=8/9 =',mp.nstr(trace_fraction(mp.mpf(8)/9),40))
    print('zero compactness =',mp.nstr(root,40),'residual =',mp.nstr(trace_fraction(root),8))
    print('weak-field coefficients =',mp.nstr(coeff1,12),mp.nstr(coeff2,12))
    print('universal cycles original/transformed =',mp.nstr(cycles,12),mp.nstr(cycles_tilde,12))
    print('nonuniversal double ratio =',mp.nstr(double_ratio,20))

if __name__=='__main__': main()

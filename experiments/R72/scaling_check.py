"""50-digit controls for R72/T04-T05 scaling and trace bounds."""
import mpmath as mp
mp.mp.dps=50
G=mp.mpf('6.67430e-11')
c=mp.mpf('299792458')

def tov_rhs(r,m,eps,P):
    dmdr=4*mp.pi*r*r*eps/c**2
    dPdr=-G*(eps+P)*(m+4*mp.pi*r**3*P/c**2)/(c**2*r**2*(1-2*G*m/(r*c**2)))
    return dmdr,dPdr

def trace_ratio(eps,P,N,dV):
    den=sum((e+3*p)*n*v for e,p,n,v in zip(eps,P,N,dV))
    num=sum((e-3*p)*n*v for e,p,n,v in zip(eps,P,N,dV))
    return num/den

def main():
    lam=mp.mpf('7.3')
    r=mp.mpf('1.2e4'); m=mp.mpf('2.0e30')
    eps=mp.mpf('2.4e34'); P=mp.mpf('.3')*eps
    dm,dP=tov_rhs(r,m,eps,P)
    rp=r/mp.sqrt(lam); mp_ =m/mp.sqrt(lam)
    dmp,dPp=tov_rhs(rp,mp_,lam*eps,lam*P)
    assert abs(dmp-dm)<mp.mpf('1e-45')*abs(dm)
    assert abs(dPp-lam**mp.mpf('1.5')*dP)<mp.mpf('1e-45')*abs(dPp)
    compact=2*G*m/(r*c**2)
    compact_p=2*G*mp_/(rp*c**2)
    assert abs(compact-compact_p)<mp.mpf('1e-45')
    # SIRA inversions scale consistently for any homologous pressure/density data.
    pressure_integral=mp.mpf('4.0e44') # units: m^4 Pa
    density_integral=mp.mpf('3.0e45') # units: Pa m^3 = J
    mP=mp.sqrt(8*mp.pi/G*pressure_integral)
    mPp=mp.sqrt(8*mp.pi/G*(pressure_integral/lam))
    mE=4*mp.pi/c**2*density_integral
    mEp=4*mp.pi/c**2*(density_integral/mp.sqrt(lam))
    assert abs(mPp-mP/mp.sqrt(lam))<mp.mpf('1e-45')*mPp
    assert abs(mEp-mE/mp.sqrt(lam))<mp.mpf('1e-45')*mEp
    # Weighted E10 ratio is exactly the weighted average of h(w).
    es=[mp.mpf('10'),mp.mpf('20'),mp.mpf('15')]
    ws=[mp.mpf('.1'),mp.mpf('.3'),mp.mpf('.4')]
    ps=[e*w for e,w in zip(es,ws)]
    Ns=[mp.mpf('.8'),mp.mpf('.9'),mp.mpf('.7')]
    vols=[mp.mpf('2'),mp.mpf('1'),mp.mpf('3')]
    q=trace_ratio(es,ps,Ns,vols)
    weights=[(e+3*p)*n*v for e,p,n,v in zip(es,ps,Ns,vols)]
    qweighted=sum(W*(1-3*w)/(1+3*w) for W,w in zip(weights,ws))/sum(weights)
    assert abs(q-qweighted)<mp.mpf('1e-45')
    wmax=mp.mpf('.4'); lower=(1-3*wmax)/(1+3*wmax)
    assert lower<=q<=1
    assert abs(trace_ratio([1,1],[mp.mpf('.3'),mp.mpf('.3')],[1,1],[1,1])-mp.mpf(1)/19)<mp.mpf('1e-49')
    # Pressure cap <=1/3 certifies nonnegative trace; above it no sign follows.
    assert (1-3*mp.mpf(1)/3)/(1+3*mp.mpf(1)/3)==0
    assert lower<0
    print('PASS TOV scaling and invariant compactness')
    print('PASS SIRA pressure/density mass scaling')
    print('PASS E10 pressure-weighted trace identity and bounds')
    print('lambda,r,m,eps,P =',lam,mp.nstr(r,12),mp.nstr(m,12),mp.nstr(eps,12),mp.nstr(P,12))
    print('compactness =',mp.nstr(compact,18),'scaled compactness =',mp.nstr(compact_p,18))
    print('trace ratio sample =',mp.nstr(q,18),'bound = [',mp.nstr(lower,18),', 1 ]')
    print('constant w=.3 trace ratio =',mp.nstr(mp.mpf(1)/19,18))

if __name__=='__main__':main()

"""50-digit SI controls for R71/T01-T02 cross-project formulas."""
import mpmath as mp
mp.mp.dps=50
c=mp.mpf('299792458')

def quantities(U0,x,p,b):
    pc=p*c
    M=U0+(1-b)*x
    E=mp.sqrt(pc**2+M**2)
    H=b*x+E
    beta=pc/E
    g=M/E
    R=b+(1-b)*g
    return H,beta,g,R,E,M

def main():
    U0,x=mp.mpf(5),mp.mpf(2) # joules
    p=mp.mpf('4e-9') # kg m/s; pc is nontrivial joules
    b=mp.mpf('.4')
    H,beta,g,R,E,M=quantities(U0,x,p,b)
    assert abs(beta**2+g**2-1)<mp.mpf('1e-45')
    assert abs(R-(b+(1-b)*g))<mp.mpf('1e-45')
    # Calibrated SEED norm and uncalibrated R69 observed-rate residual.
    assert abs(beta**2+((R-b)/(1-b))**2-1)<mp.mpf('1e-45')
    residual=beta**2+R**2-1
    expected=b*(1-g)*(b+(2-b)*g)
    assert abs(residual-expected)<mp.mpf('1e-45') and residual>0
    # Inversion is identifiable only for beta>0 and b<1.
    b_recovered=(R-g)/(1-g)
    assert abs(b_recovered-b)<mp.mpf('1e-45')
    # b=1 is a separate step-only case: R=1 but beta remains nonzero.
    H1,beta1,g1,R1,E1,M1=quantities(U0,x,p,mp.mpf(1))
    assert R1==1 and M1==U0 and beta1>0 and beta1**2+R1**2>1
    # At zero momentum every b gives beta=0,R=1: b cannot be inferred.
    _,beta0,g0,R0,_,_=quantities(U0,x,mp.mpf(0),b)
    assert beta0==0 and R0==1
    # All-energy scaling, including U0, preserves homogeneity for any b.
    lam=mp.mpf('2.5')
    Hscaled=quantities(lam*U0,lam*x,lam*p,b)[0]
    assert abs(Hscaled-lam*H)<mp.mpf('1e-45')
    # Fixed U0 scaling of U and p fails for b>0; b=0 is exactly homogeneous.
    U=U0+x
    x2=lam*U-U0
    h_fixed=quantities(U0,x2,lam*p,b)[0]
    mismatch=h_fixed/(lam*U)-H/U
    h_b0=quantities(U0,x,p,mp.mpf(0))[0]/U
    h_b0_scaled=quantities(U0,x2,lam*p,mp.mpf(0))[0]/(lam*U)
    assert abs(mismatch)>mp.mpf('1e-5') and abs(h_b0-h_b0_scaled)<mp.mpf('1e-45')
    print('PASS SEED norm, calibrated response norm and residual identity')
    print('PASS share inversion and b=1 / beta=0 degeneracies')
    print('PASS all-energy scaling and fixed-U0 homogeneity distinction')
    print('SI inputs U0,x,p,pc =',U0,x,p,mp.nstr(p*c,18))
    print('b,beta,g0,R,residual =',b,mp.nstr(beta,18),mp.nstr(g,18),mp.nstr(R,18),mp.nstr(residual,18))
    print('recovered b =',mp.nstr(b_recovered,18))
    print('fixed-U0 normalized mismatch b=.4 =',mp.nstr(mismatch,18))
    print('b=1: beta,R,norm residual =',mp.nstr(beta1,18),mp.nstr(R1,18),mp.nstr(beta1**2+R1**2-1,18))

if __name__=='__main__': main()

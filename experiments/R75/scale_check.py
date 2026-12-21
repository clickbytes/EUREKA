"""50-digit controls for R75/T01-T02 two-origin scales and mass action."""
import mpmath as mp
mp.mp.dps=50
c=mp.mpf('299792458')

def mass(a,b,L,H): return a*L+b*H

def infer_ratio(r,aA,bA,aB,bB):
    den=r*bB-bA
    if den==0: raise ValueError('singular ratio inverse')
    x=(aA-r*aB)/den
    if x<=0: raise ValueError('ratio outside positive-scale domain')
    return x

def main():
    L=mp.mpf('4.0e26'); H=mp.mpf('1.6e26')
    aA,bA,aB,bB=map(mp.mpf,['.7','.2','.3','.5'])
    ma,mb=mass(aA,bA,L,H),mass(aB,bB,L,H)
    ratio=ma/mb; x=infer_ratio(ratio,aA,bA,aB,bB)
    assert abs(x-H/L)<mp.mpf('1e-45')
    # S1 common scale multiplies all masses, preserving the ratio.
    s=mp.mpf('3.7')
    assert mass(aA,bA,s*L,s*H)/(mass(aB,bB,s*L,s*H))==ratio
    # Proportional coefficients make the ratio constant and x unidentifiable.
    rp=mass(1,2,L,H)/mass(2,4,L,H)
    assert rp==mp.mpf('.5')
    try: infer_ratio(rp,1,2,2,4)
    except ValueError: pass
    else: raise AssertionError('proportional inverse not rejected')
    # Finite-ratio admissibility: an outside ratio reconstructs nonpositive x.
    try: infer_ratio(mp.mpf('.1'),aA,bA,aB,bB)
    except ValueError: pass
    else: raise AssertionError('invalid ratio accepted')
    # S2/S3 rest differential and relativistic finite-velocity action.
    fA,fB=bA*H/ma,bB*H/mb
    delta_p=mp.mpf('2e-20') # m^-1
    da0=-c*c*(fA-fB)*delta_p
    beta=mp.mpf('.6'); gamma=1/mp.sqrt(1-beta**2)
    daV=da0/gamma**2
    # Relativistic Euler-Lagrange residual, with m'/m=f delta'.
    m=mp.mpf(2); md=m*fA*delta_p; v=beta*c
    acc=-c*c*md/m/gamma**2
    residual=(m*gamma**3*acc + md*gamma*v**2 + md*c**2/gamma)
    assert abs(residual)<mp.mpf('1e-45')*abs(md*c*c)
    assert abs(daV-da0/gamma**2)<mp.mpf('1e-45') and da0>0 and daV>0
    print('PASS finite two-origin ratio inversion and common scaling')
    print('PASS proportional coefficients and invalid-ratio controls')
    print('PASS variable-mass relativistic action, rest and finite velocity')
    print('Lambda,H,mA,mB,ratio,x =',mp.nstr(L,12),mp.nstr(H,12),mp.nstr(ma,12),mp.nstr(mb,12),mp.nstr(ratio,18),mp.nstr(x,18))
    print('proportional ratio =',mp.nstr(rp,12))
    print('delta_prime, a_diff_rest, a_diff_beta_.6 =',mp.nstr(delta_p,12),mp.nstr(da0,18),mp.nstr(daV,18))
    print('Euler-Lagrange residual =',mp.nstr(residual,8))

if __name__=='__main__':main()

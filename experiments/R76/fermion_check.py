"""50-digit controls for R76 T01/T05 cold Fermi gas and material trace."""
import mpmath as mp
mp.mp.dps=50
c=mp.mpf('299792458')
hbar=mp.mpf('1.054571817e-34')
me=mp.mpf('9.1093837139e-31')
mpion=mp.mpf('1.67262192595e-27')
alpha=mp.mpf('7.2973525643e-3')

def mean_kin(x):
    return 3*mp.quad(lambda z:z*z*(mp.sqrt(1+z*z)-1),[0,x])/x**3*me*c*c

def mean_closed(x):
    return me*c*c*(3/(8*x**3)*(x*(2*x*x+1)*mp.sqrt(1+x*x)-mp.asinh(x))-1)

def density(x): return (me*c*x/hbar)**3/(3*mp.pi**2)

def gas_pressure(x):
    pref=me**4*c**5/(24*mp.pi**2*hbar**3)
    return pref*(x*(2*x*x-3)*mp.sqrt(1+x*x)+3*mp.asinh(x))

def gas_eps(x):
    n=density(x)
    return n*(me*c*c+mean_closed(x))

def main():
    tol=mp.mpf('1e-35')
    for x in [mp.mpf('1e-3'),mp.mpf(1),mp.mpf(1000)]:
        n=density(x); ek=mean_kin(x); eps=gas_eps(x)
        mu=me*c*c*mp.sqrt(1+x*x)
        p=gas_pressure(x)
        assert abs(ek-mean_closed(x))<tol*me*c*c*(1+x)
        assert abs(mu-(eps+p)/n)<tol*mu
        assert abs(n*mu-eps-p)<tol*max(p,mp.mpf(1))
    xsmall=mp.mpf('1e-5'); xlarge=mp.mpf('1e4')
    psmall=gas_pressure(xsmall)/(density(xsmall)*me*c*c*xsmall**2/5)
    plarge=gas_pressure(xlarge)/(density(xlarge)*me*c*c*xlarge/4)
    assert abs(psmall-1)<mp.mpf('1e-8') and abs(plarge-1)<mp.mpf('1e-7')
    # Local material EOS: fixed-composition ion rest, ideal gas and Coulomb n^(4/3).
    x=mp.mpf('2.3'); n=density(x); mu_e=mp.mpf(2)
    A=mp.mpf('.9')*alpha*hbar*c*(4*mp.pi/3)**(mp.mpf(1)/3)
    eps_c=-A*n**(mp.mpf(4)/3); p_c=-(mp.mpf(1)/3)*A*n**(mp.mpf(4)/3)
    eps_i=n*mu_e*mpion*c*c; p_i=mp.mpf(0)
    eps_tot=gas_eps(x)+eps_i+eps_c
    p_tot=gas_pressure(x)+p_i+p_c
    trace=eps_tot-3*p_tot
    gas_trace=me**4*c**5/(mp.pi**2*hbar**3)*mp.quad(lambda z:z*z/mp.sqrt(1+z*z),[0,x])
    assert abs(trace-(gas_trace+eps_i))<tol*eps_tot
    assert abs(eps_c-3*p_c)<tol*abs(eps_c) and trace>0
    print('PASS mean integral, thermodynamic pressure and chemical potential')
    print('PASS nonrelativistic and ultrarelativistic pressure limits')
    print('PASS gas+Coulomb+ion local trace identity')
    print('x_small,x_large,pressure ratios =',xsmall,xlarge,mp.nstr(psmall,18),mp.nstr(plarge,18))
    print('SI x=2.3: n,mu_total,eps_total,P_total =',mp.nstr(n,12),mp.nstr((eps_tot+p_tot)/n,12),mp.nstr(eps_tot,12),mp.nstr(p_tot,12))
    print('eps_coulomb, P_coulomb, trace =',mp.nstr(eps_c,12),mp.nstr(p_c,12),mp.nstr(trace,12))

if __name__=='__main__':main()

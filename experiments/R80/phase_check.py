"""50-digit SI controls for R80 T01/T04 phase, cycles and entropy cutoff."""
import mpmath as mp
mp.mp.dps=50
c=mp.mpf('299792458')
h=mp.mpf('6.62607015e-34')
hbar=h/(2*mp.pi)
G=mp.mpf('6.67430e-11')
kB=mp.mpf('1.380649e-23')
mpl=mp.sqrt(hbar*c/G)

def lifetimes(M0,Mf,g):
    t=G**2/(3*g*hbar*c**4)*(M0**3-Mf**3)
    phi=(M0**4-Mf**4)/(4*g*mpl**4)
    cyc=phi/(2*mp.pi)
    s0=4*mp.pi*(M0/mpl)**2
    sf=4*mp.pi*(Mf/mpl)**2
    return t,phi,cyc,s0,sf

def main():
    # Exact phase-cycle conversion for a constant-mass 1 kg worldline lasting 1 s.
    M=mp.mpf(1); tau=mp.mpf(1)
    phi=M*c*c*tau/hbar
    tick=h/(M*c*c)
    cycles=tau/tick
    assert abs(phi-2*mp.pi*cycles)<mp.mpf('1e-45')*phi
    # E5 photon-only constant g, with a nonzero semiclassical cutoff.
    M0=mp.mpf('1e12'); Mf=M0/10; g=1/(15360*mp.pi)
    t,phase,ncycle,s0,sf=lifetimes(M0,Mf,g)
    tE5=5120*mp.pi*G**2/(hbar*c**4)*(M0**3-Mf**3)
    assert abs(t-tE5)<mp.mpf('1e-45')*t
    assert abs(phase-(s0**2-sf**2)/(64*mp.pi**2*g))<mp.mpf('1e-45')*phase
    assert abs(phase-2*mp.pi*ncycle)<mp.mpf('1e-45')*phase
    assert abs((s0**2-sf**2)/(128*mp.pi**3*g)-ncycle)<mp.mpf('1e-45')*ncycle
    # Variable positive g(M) bounded between g and 1.2g: phase lies between endpoint bounds.
    gfun=lambda m:g*(1+mp.mpf('.2')*m/M0)
    phase_var=G**2/(hbar**2*c**2)*mp.quad(lambda m:m**3/gfun(m),[Mf,M0])
    low=(M0**4-Mf**4)/(4*(mp.mpf('1.2')*g*mpl**4))
    high=(M0**4-Mf**4)/(4*g*mpl**4)
    assert low<phase_var<high
    print('PASS exact angular-phase to cycle conversion')
    print('PASS E5 cutoff lifetime and entropy normalization')
    print('PASS bounded variable-g phase interval')
    print('one-second one-kg phase, cycles, tick[s] =',mp.nstr(phi,18),mp.nstr(cycles,18),mp.nstr(tick,18))
    print('M0,Mf,g,t[s] =',mp.nstr(M0,12),mp.nstr(Mf,12),mp.nstr(g,12),mp.nstr(t,12))
    print('S0/kB,Sf/kB,phase[radians],cycles =',mp.nstr(s0,12),mp.nstr(sf,12),mp.nstr(phase,12),mp.nstr(ncycle,12))
    print('variable-g phase and bounds =',mp.nstr(phase_var,12),mp.nstr(low,12),mp.nstr(high,12))

if __name__=='__main__':main()

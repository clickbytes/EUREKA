"""Independent SIRA-style pressure/density sample bounds and paired controls."""
from math import sqrt, pi
from autonomous_check import regular_profile

W=0.05
R=__import__('math').exp(4)
REL=0.002  # declared synthetic interval half-width, fixed before running tests


def monotone_intervals(vals_lo, vals_hi):
    lo=list(vals_lo); hi=list(vals_hi)
    for i in range(len(lo)-2,-1,-1):
        lo[i]=max(lo[i],lo[i+1])
    for i in range(1,len(hi)):
        hi[i]=min(hi[i],hi[i-1])
    if any(a>b for a,b in zip(lo,hi)):
        raise ValueError("inconsistent monotone sensor intervals")
    return lo,hi


def pressure_sq_bounds(rows, intervals=False):
    r=[x['r'] for x in rows]
    p=[x['P'] for x in rows]
    if intervals:
        pl=[x*(1-REL) for x in p]; ph=[x*(1+REL) for x in p]
        lo,hi=monotone_intervals(pl,ph)
        n=len(r); cl=[0.0]*n; cu=[0.0]*n
        for i in range(n-1):
            cl[i]+=r[i]**4; cl[i+1]-=r[i]**4
            cu[i]+=r[i+1]**4; cu[i+1]-=r[i+1]**4
        floor=hi[-1]
        vl=[max(x,floor) for x in lo[:-1]]+[floor]
        low=sum(a*x for a,x in zip(cl,vl))
        high=sum(max(a*x,a*y) for a,x,y in zip(cu,lo,hi))
        wmax=max(ph_i/(e*(1-REL)) for ph_i,e in zip(ph,[x['eps'] for x in rows]) if e>0)
        return 8*pi*max(0,low),8*pi*max(0,high),wmax
    return (8*pi*sum(r[i]**4*(p[i]-p[i+1]) for i in range(len(r)-1)),
            8*pi*sum(r[i+1]**4*(p[i]-p[i+1]) for i in range(len(r)-1)),W)


def density_bounds(rows, intervals=False):
    r=[x['r'] for x in rows]; e=[x['eps'] for x in rows]
    if intervals:
        elo=[x*(1-REL) for x in e]; ehi=[x*(1+REL) for x in e]
    else: elo=e; ehi=e
    low=high=0.0
    for i in range(len(r)-1):
        shell=4*pi/3*(r[i+1]**3-r[i]**3)
        low+=shell*min(elo[i],elo[i+1])
        high+=shell*max(ehi[i],ehi[i+1])
    return low,high


def certified_lower_sq(rows, plo, phi, elo):
    r=[x['r'] for x in rows]
    # cumulative Newtonian upper mass at each sensor radius
    mNhi=[0.0]
    cum=0.0
    for i in range(len(r)-1):
        drop=max(0.0,phi[i]-plo[i+1])
        cum+=8*pi*r[i+1]**4*drop
        mNhi.append(sqrt(max(0.0,cum)))
    total=0.0; capped=False
    for i in range(len(r)-1):
        drop=max(0.0,plo[i]-phi[i+1])
        if r[i]==0 or drop==0: continue
        wbar=phi[i]/elo[i+1] if elo[i+1]>0 else float('inf')
        chi=2*mNhi[i+1]/r[i]
        if chi>=1 or not (wbar<float('inf')):
            capped=True; continue
        qbar=(1+wbar)*(1+3*wbar)/(1-chi)
        total+=8*pi*r[i]**4*drop/qbar
    return total,capped


def run(n_intervals):
    # Enough log-radius RK4 steps to align exactly with the requested samples.
    profile=regular_profile(w=W,eps_c=1.0,R=R,r0=1e-4,
                            n_steps=512*n_intervals,n_samples=n_intervals+1)
    rows=profile
    actual=rows[-1]['m']
    plo2,phi2,_=pressure_sq_bounds(rows,False)
    pilo2,pihi2,wmax=pressure_sq_bounds(rows,True)
    elo,ehi=density_bounds(rows,True)
    dlow,dhigh=density_bounds(rows,False)
    empirical_lo=sqrt(pilo2)/(1+2.6*wmax)
    cert2,capped=certified_lower_sq(rows,[x['P']*(1-REL) for x in rows],
                                    [x['P']*(1+REL) for x in rows],
                                    [x['eps']*(1-REL) for x in rows])
    certlo=sqrt(cert2)
    pint=(empirical_lo,sqrt(pihi2)); dint=(elo,ehi)
    cint=(certlo,sqrt(pihi2))
    overlap=lambda a,b: max(a[0],b[0])<=min(a[1],b[1])
    return {"n":n_intervals+1,"actual":actual,"exact_p":(sqrt(plo2),sqrt(phi2)),
            "interval_p":(sqrt(pilo2),sqrt(pihi2)),"wmax":wmax,
            "empirical":pint,"density":dint,"certified":cint,
            "overlap_emp":overlap(pint,dint),"overlap_cert":overlap(cint,dint),
            "gap":empirical_lo-actual,"Pedge":rows[-1]['P'],"chi":rows[-1]['chi'],
            "mass_density_exact":(dlow,dhigh),"capped":capped}


def main():
    # Independent sampler refinement on the 64-interval finite-sensor case.
    coarse=regular_profile(w=W,eps_c=1.0,R=R,r0=1e-4,n_steps=512*64,n_samples=65)
    fine=regular_profile(w=W,eps_c=1.0,R=R,r0=1e-4,n_steps=1024*64,n_samples=65)
    refine=abs(fine[-1]['m']-coarse[-1]['m'])/fine[-1]['m']
    assert refine < 1e-8
    print(f"ODE refinement 64 intervals relative mass change={refine:.3g}")
    # T02 exact sensor resolution comparison.
    for ni in (32,64,128,256,512,1024,2048):
        rows=regular_profile(w=W,eps_c=1.0,R=R,r0=1e-4,
                             n_steps=512*ni,n_samples=ni+1)
        actual=rows[-1]['m']
        plo2,phi2,_=pressure_sq_bounds(rows,False)
        lo=sqrt(plo2)/(1+2.6*W)
        dlo,dhi=density_bounds(rows,False)
        assert dlo<=actual<=dhi
        if ni==2048:
            assert lo>actual
        if ni in (1024,2048):
            print(f"T05 exact pair intervals={ni} density=[{dlo:.12g},{dhi:.12g}] empirical_overlap={lo<=dhi and sqrt(phi2)>=dlo}")
        print(f"T02 exact intervals={ni} readings={ni+1} actual={actual:.12g} Plo={sqrt(plo2):.12g} Phi={sqrt(phi2):.12g} guard_lo={lo:.12g} gap={lo-actual:.12g}")
    # T05 exact and predeclared ±0.2% pressure/density sensor cases.
    for ni in (32,64,128):
        o=run(ni)
        print(f"T05 intervals={ni} readings={o['n']} Pedge={o['Pedge']:.12g} chi={o['chi']:.12g} wmax={o['wmax']:.12g} actual={o['actual']:.12g} empirical=[{o['empirical'][0]:.12g},{o['empirical'][1]:.12g}] density=[{o['density'][0]:.12g},{o['density'][1]:.12g}] overlap={o['overlap_emp']} certified=[{o['certified'][0]:.12g},{o['certified'][1]:.12g}] overlap={o['overlap_cert']} capped={o['capped']}")
        assert o['density'][0] <= o['actual'] <= o['density'][1]
        assert not o['capped']
        assert o['certified'][0]<=o['actual']<=o['certified'][1]
    print("PASS R74/T02 sampled pressure bounds and T05 paired exact/interval sensor controls")

if __name__ == '__main__': main()

"""Independent regular-center constant-w TOV solver in log-radius variables.

API: regular_profile(w, eps_c, R, r0, n_steps, n_samples) returns a centre
row plus log-uniform radial sample dictionaries in geometrized G=c=1 units.
"""
import math

def _rhs(y,q,w):
    if not 0.0 <= y < 1.0 or q<=0.0:
        raise ValueError('TOV state left the regular untrapped domain')
    return (2*q-y, q*(2-(1+w)/w*(y/2+w*q)/(1-y)))

def _center_state(r,w,eps_c):
    aeps=2*math.pi*eps_c**2*(1+w)*(1/3+w)/w
    q=4*math.pi*eps_c*r*r-4*math.pi*aeps*r**4
    y=8*math.pi*eps_c*r*r/3-8*math.pi*aeps*r**4/5
    return y,q

def regular_profile(w=.05, eps_c=1.0, R=math.exp(4), r0=1e-4,
                    n_steps=65536, n_samples=129):
    """Return [{r,m,eps,P,chi}, ...] incl. exact centre and log-radius grid.

    Constant EOS P=w*eps. Positive-radius samples are log-uniform r0..R.
    n_steps must be divisible by n_samples-1. chi=2m/r. G=c=1.
    """
    if not (w>0 and eps_c>0 and R>r0>0 and n_samples>=2 and n_steps%(n_samples-1)==0):
        raise ValueError('invalid EOS, center, range, or sampling divisibility')
    t0,t1=math.log(r0),math.log(R)
    h=(t1-t0)/n_steps
    y,q=_center_state(r0,w,eps_c)
    rows=[dict(r=0.0,m=0.0,eps=eps_c,P=w*eps_c,chi=0.0)]
    stride=n_steps//(n_samples-1)
    for i in range(1,n_steps+1):
        k1=_rhs(y,q,w)
        k2=_rhs(y+h*k1[0]/2,q+h*k1[1]/2,w)
        k3=_rhs(y+h*k2[0]/2,q+h*k2[1]/2,w)
        k4=_rhs(y+h*k3[0],q+h*k3[1],w)
        y += h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6
        q += h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6
        if i%stride==0:
            t=t0+h*i; r=math.exp(t); m=y*r/2; eps=q/(4*math.pi*r*r)
            rows.append(dict(r=r,m=m,eps=eps,P=w*eps,chi=y))
    return rows

def main():
    # Independent convergence in both center-start radius and RK4 resolution.
    variants=[(1e-3,32768),(1e-4,32768),(1e-5,32768),(1e-4,65536)]
    ends=[]
    for r0,n in variants:
        z=regular_profile(r0=r0,n_steps=n)[-1]
        assert z['chi']<1 and z['m']>0 and z['P']>0 and z['eps']>0
        ends.append(z)
    ref=ends[-1]
    errors=[max(abs(z[k]-ref[k])/(1+abs(ref[k])) for k in ('m','eps','P','chi')) for z in ends]
    assert max(errors)<1e-8
    # Central series and exact EOS/mass relations.
    assert regular_profile(n_steps=128,n_samples=129)[0]['m']==0
    rows=regular_profile(n_steps=32768)
    assert max(abs(row['P']/.05-row['eps'])/(1+row['eps']) for row in rows[1:])<1e-13
    # Invalid range controls.
    for args in [dict(w=0),dict(r0=0),dict(n_steps=10,n_samples=4)]:
        try: regular_profile(**args)
        except ValueError: pass
        else: raise AssertionError('invalid profile input accepted')
    print('PASS autonomous TOV and regular-center convergence')
    print('PASS exact EOS and center/mass controls')
    print('PASS invalid-domain controls')
    print('r0,n_steps,endpoint_chi,m,eps,P,rel_error_vs_ref')
    for (r0,n),z,e in zip(variants,ends,errors):
        print(f'{r0:g},{n},{z["chi"]:.15g},{z["m"]:.15g},{z["eps"]:.15g},{z["P"]:.15g},{e:.3e}')

if __name__=='__main__': main()

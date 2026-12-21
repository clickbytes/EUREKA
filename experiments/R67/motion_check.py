"""50-digit independent controls for R67/T01-T02 in c=T=a=1 units."""
import mpmath as mp

mp.mp.dps = 50

def vel(w):
    return w/mp.sqrt(1+w*w)

def clock(w):
    return 1/mp.sqrt(1+w*w)

def envelopes(t, w0, w1, a=1, C=mp.inf, T=1):
    lo = max(mp.mpf(0), w0-a*t, w1-a*(T-t))
    hi = min(C, w0+a*t, w1+a*(T-t))
    return lo, hi

def integ(fn, w0, w1, a=1, C=mp.inf, T=1, s=None):
    # Split at pairwise crossings of all affine candidates: 0, cap, endpoint
    # cones, and threshold. This makes every quadrature segment smooth.
    lines=[(0,mp.mpf(0)),(-a,w0),(a,w1-a*T),(a,w0),(-a,w1+a*T)]
    if C != mp.inf: lines.append((0,C))
    if s is not None: lines.append((0,s))
    pts={mp.mpf(0),mp.mpf(T)}
    for i,(m1,b1) in enumerate(lines):
        for m2,b2 in lines[i+1:]:
            if m1!=m2:
                t=(b2-b1)/(m1-m2)
                if 0<t<T: pts.add(t)
    def y(t):
        lo, hi = envelopes(t,w0,w1,a,C,T)
        w = (min(hi,max(lo,s)) if s is not None else hi)
        return fn(w)
    return mp.quad(y,sorted(pts))

def compatible(w0,w1,a,T,C=mp.inf):
    return (a>=0 and T>0 and w0>=0 and w1>=0 and w0<=C and w1<=C
            and abs(w1-w0)<=a*T)

def main():
    w0,w1=mp.mpf('.3'),mp.mpf('.1')
    dmin=integ(vel,w0,w1,s=0)
    dmax=integ(vel,w0,w1)
    assert 0 < dmin < dmax
    # Endpoint values are respected, and the prescribed initial value differs
    # from the rest-to-rest envelope's zero endpoint.
    dr2=integ(vel,0,0)
    assert envelopes(0,w0,w1)[1] == w0 and envelopes(0,0,0)[1] == 0
    # T02: intermediate feasible distance and threshold profile.
    target=(dmin+dmax)/2
    left,right=mp.mpf(0),mp.mpf(2)
    for _ in range(80):
        mid=(left+right)/2
        if integ(vel,w0,w1,s=mid) < target: left=mid
        else: right=mid
    s=(left+right)/2
    got=integ(vel,w0,w1,s=s)
    tau=integ(clock,w0,w1,s=s)
    assert abs(got-target) < mp.mpf('1e-20') and 0<tau<1
    # Degenerate and invalid controls.
    assert integ(vel,0,0,a=0)==0
    # Endpoint incompatibility |w1-w0|>aT must be rejected before integration.
    assert not compatible(mp.mpf('.1'),mp.mpf('.8'),mp.mpf('.5'),1)
    # Speed cap lower than prescribed endpoint is invalid.
    assert not compatible(mp.mpf('.3'),mp.mpf('.1'),1,1,C=mp.mpf('.2'))
    print('PASS endpoint envelopes, range and threshold controls')
    print('PASS endpoint-omission, rest and invalid-input controls')
    print('Dmin =',mp.nstr(dmin,40))
    print('Dmax =',mp.nstr(dmax,40))
    print('Dtarget =',mp.nstr(target,40),'threshold =',mp.nstr(s,30))
    print('Dcheck =',mp.nstr(got,40),'tau =',mp.nstr(tau,40))

if __name__=='__main__': main()

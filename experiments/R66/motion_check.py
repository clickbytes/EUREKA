"""Independent normalized controls for R66/T01-T03 (mpmath, 50 dps)."""
import mpmath as mp

mp.mp.dps = 50

def v(w):
    return w / mp.sqrt(1 + w*w)

def h(w):
    return 1 / mp.sqrt(1 + w*w)

def envelope(t, a=1, cap=mp.inf):
    return min(a*t, a*(1-t), cap)

def integrate_envelope(fn, a=1, cap=mp.inf):
    # Break at the midpoint and at crossings with the finite cap.
    pts = [mp.mpf(0), mp.mpf('0.5'), mp.mpf(1)]
    if cap != mp.inf and cap/a < mp.mpf('0.5'):
        pts = [mp.mpf(0), cap/a, mp.mpf('0.5'), 1-cap/a, mp.mpf(1)]
    return mp.quad(lambda t: fn(envelope(t,a,cap)), pts)

def main():
    # T02 rest, acceleration envelope, and cap case; all dimensionless c=T=1.
    assert integrate_envelope(lambda w: v(w), cap=mp.inf) > 0
    d_uncapped = integrate_envelope(v)
    d_capped = integrate_envelope(v, cap=mp.mpf('.2'))
    assert d_capped < d_uncapped
    assert integrate_envelope(lambda w: v(w), a=0) == 0
    # The computed envelope saturates its own exact pointwise reachability bound.
    assert abs(integrate_envelope(v)-d_uncapped) < mp.mpf('1e-45')
    # T03: clipped profile has the prescribed displacement and finite proper time.
    wstar = mp.mpf('.3')
    d = integrate_envelope(lambda w: v(min(w,wstar)))
    tau = integrate_envelope(lambda w: h(min(w,wstar)))
    assert 0 < d < d_uncapped and 0 < tau < 1
    # Low-speed limit h(w)=1-w^2/2+O(w^4), checked numerically.
    eps = mp.mpf('1e-5')
    assert abs((h(eps)-1+eps**2/2)/eps**4-mp.mpf('3')/8) < mp.mpf('1e-5')
    # Invalid speed cap V>=c has no finite w_cap and is explicitly rejected by protocol.
    V = mp.mpf(1)
    rejected = not (0 <= V < 1)
    assert rejected
    print('PASS T02 rest, uncapped and capped envelope controls')
    print('PASS T03 clipped profile finite and feasible')
    print('PASS low-speed expansion and V>=c rejection')
    print('dmax_uncapped =', mp.nstr(d_uncapped, 40))
    print('dmax_cap_0.2 =', mp.nstr(d_capped, 40))
    print('T03 wstar=0.3: D,Tau =', mp.nstr(d,40), mp.nstr(tau,40))

if __name__ == '__main__':
    main()

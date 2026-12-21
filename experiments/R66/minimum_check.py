"""Independent numerical controls for R66/T04 (normalized units)."""
import math
import mpmath as mp

mp.mp.dps = 50

def v(w): return w/mp.sqrt(1+w*w)
def h(w): return 1/mp.sqrt(1+w*w)
def g(w): return 1-h(w)
def r(w): return g(w)/v(w) if w else mp.mpf('0')
def A(w): return 2*mp.quad(v, [0,w])
def B(w): return 2*mp.quad(g, [0,w])

# Symbolic identities written as high precision residual controls.
for w in (mp.mpf('.1'), mp.mpf('.7'), mp.mpf('1.4')):
    assert abs(v(w)**2*(1+w*w)-w*w) < mp.mpf('1e-48')
    assert abs(r(w)-v(w)/(1+h(w))) < mp.mpf('1e-48')
    assert r(w) > 0
assert r(mp.mpf('.7')) < r(mp.mpf('1.4'))

# Construct a ramp/plateau/rest extremizer: choose W=.5, T=2, a=c=1.
W, T, D = mp.mpf('.5'), mp.mpf('2'), mp.mpf('.4')
remD = D-A(W)
assert remD >= 0
plateau = remD/v(W)
assert plateau <= T-2*W
rest = T-2*W-plateau
J = B(W)+r(W)*remD
tau = T-J
assert rest >= 0
assert abs((A(W)+plateau*v(W))-D) < mp.mpf('1e-48')
assert abs((2*W+plateau+rest)-T) < mp.mpf('1e-48')

# Split-lobe competitor: two triangular lobes of peak H=.2, separated by
# rest, with T=2. This gives D=2A(H). Find the largest feasible one-pulse
# peak from D=A(W)+(T-2W)v(W), then compare the exact proper times.
H = mp.mpf('.2')
Dsplit = 2*A(H)
lo, hi = H, mp.mpf('.5')
for _ in range(200):
    mid = (lo+hi)/2
    if A(mid) <= Dsplit:
        lo = mid
    else:
        hi = mid
Wopt = lo
assert Dsplit <= A(Wopt)+(T-2*Wopt)*v(Wopt)
tau_opt = T-B(Wopt)-r(Wopt)*(Dsplit-A(Wopt))
tau_split = T-2*B(H)
assert tau_opt <= tau_split + mp.mpf('1e-45')
print('PASS normalized identities and positive r monotonicity control')
print('PASS clipped pulse feasibility: W=', mp.nstr(W, 8), 'D=', mp.nstr(D, 8), 'tau=', mp.nstr(tau, 12))
print('PASS split triangular lobes: tau_opt=', mp.nstr(tau_opt, 12), 'tau_split=', mp.nstr(tau_split, 12))
print('precision=50 dps; tolerance=1e-8 normalized (residual checks stricter)')

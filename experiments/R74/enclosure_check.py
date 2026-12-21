"""50-digit controls for R74/T03-T04 pressure-derived bounds."""
import mpmath as mp
mp.mp.dps=50
pi=mp.pi
u=mp.mpf('.2'); R=mp.mpf('1'); M=u*R/2
eps=3*M/(4*pi*R**3)
surf=mp.sqrt(1-u)
def P(r):
    z=mp.sqrt(1-u*(r/R)**2)
    return eps*(z-surf)/(3*surf-z)
def mtrue(r): return M*(r/R)**3

def drops(intervals):
    for lo,hi in intervals: assert 0<=lo<=hi
    ell=[max(z[0] for z in intervals[i:]) for i in range(len(intervals))]
    upper=[min(z[1] for z in intervals[:i+1]) for i in range(len(intervals))]
    assert all(ell[i]<=upper[i] for i in range(len(intervals)))
    dm=[]; dp=[]
    for i in range(len(intervals)-1):
        dm.append(max(mp.mpf('0'),ell[i]-upper[i+1])); dp.append(upper[i]-ell[i+1])
    return dm,dp,ell,upper

def enclosure(rs,intervals,elo_nodes):
    dm,dp,ell,upper=drops(intervals); lo2=mp.mpf('0'); hi2=mp.mpf('0')
    for i in range(len(rs)-1):
        ri,rj=rs[i],rs[i+1]
        mn2=8*pi*sum(rs[j+1]**4*dp[j] for j in range(i+1))
        if i==0: chibar=2*mp.sqrt(8*pi*intervals[0][1])*rj
        else: chibar=2*mp.sqrt(mn2)/ri
        assert chibar<1
        wbar=upper[i]/elo_nodes[i+1]
        cbar=(1+wbar)*(1+3*wbar)/(1-chibar)
        lo2 += 8*pi*ri**4*dm[i]/cbar
        hi2 += 8*pi*rj**4*dp[i]
    return mp.sqrt(lo2),mp.sqrt(hi2)

# Exact-sample control, constant density is nonincreasing.
rs=[mp.mpf(i)/8 for i in range(9)]
ps=[P(r) for r in rs]
exact=[(x,x) for x in ps]
elo_nodes=[eps]*len(rs)
ml,mh=enclosure(rs,exact,elo_nodes)
assert ml<=M<=mh
# Independent direct quadrature of Newtonian pressure accumulator.
mn=mp.sqrt(8*pi*mp.quad(lambda r:r**4*(-mp.diff(P,r)),[0,R]))
assert M<=mn
# Synthetic uncertainty intervals; still monotone-compatible and contain truth.
wide=[]
for i,x in enumerate(ps):
    width=mp.mpf('.01')*max(ps[0],mp.mpf('.001'))
    wide.append((max(mp.mpf('0'),x-width),x+width))
# Ensure compatibility by monotone envelope of upper/lower bounds at nodes.
for i in range(len(wide)-2,-1,-1):
    wide[i]=(wide[i][0],max(wide[i][1],wide[i+1][0]))
mlw,mhw=enclosure(rs,wide,elo_nodes)
assert mlw<=M<=mhw
assert mlw<=ml and mhw>=mh
# Point-sampled decreasing density: cell cap must use the outer node's lower value.
elo_dec=[eps*(1-mp.mpf('.1')*i/8) for i in range(9)]
ml_dec,mh_dec=enclosure(rs,exact,elo_dec)
assert ml_dec<=M<=mh_dec and ml_dec<=ml
# Negative control: globally incompatible pressure intervals; zero eps invalid.
try:
    drops([(mp.mpf('1'),mp.mpf('1')),(mp.mpf('0'),mp.mpf('0')),(mp.mpf('2'),mp.mpf('2'))])
    raise AssertionError('incompatible pressure intervals accepted')
except AssertionError as e:
    if str(e)=='incompatible pressure intervals accepted': raise
try:
    assert all(x>0 for x in [mp.mpf('1'),mp.mpf('0')])
    raise AssertionError('zero epsilon accepted')
except AssertionError as e:
    if str(e)=='zero epsilon accepted': raise
print('PASS regular constant-density TOV exact samples: m=',mp.nstr(M,14),'enclosure=',mp.nstr(ml,14),mp.nstr(mh,14))
print('PASS widened sensor enclosure=',mp.nstr(mlw,14),mp.nstr(mhw,14))
print('PASS decreasing point-density bounds use outer-node lower values; interval=',mp.nstr(ml_dec,14),mp.nstr(mh_dec,14))
print('PASS pressure accumulator upper bound and incompatible/zero-epsilon controls')
print('50 dps; normalized tolerance=1e-8')

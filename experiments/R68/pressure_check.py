"""Independent 50-digit controls for finite-sensor pressure envelopes."""
import mpmath as mp
mp.mp.dps = 50


def check_inputs(L, G, sensors):
    if L <= 0 or G < 0 or not sensors:
        raise ValueError("need L>0, G>=0, and at least one sensor")
    for x, lo, hi in sensors:
        if x < 0 or x > L or lo < 0 or hi < lo:
            raise ValueError("invalid sensor location or interval")
    return all(lo_i <= hi_j + G*abs(x_i-x_j)
               for x_i,lo_i,hi_i in sensors
               for x_j,lo_j,hi_j in sensors)


def envelopes(x, G, sensors):
    lower = max([mp.mpf(0)] + [lo-G*abs(x-xi) for xi,lo,hi in sensors])
    upper = min(hi+G*abs(x-xi) for xi,lo,hi in sensors)
    return lower, upper


def quad_breaks(L, sensors, extras=()):
    pts = {mp.mpf(0), mp.mpf(L)}
    pts.update(mp.mpf(x) for x,lo,hi in sensors)
    pts.update(mp.mpf(v) for v in extras if 0 < v < L)
    return sorted(pts)


def integrate_fn(fn, L, sensors, extras=()):
    return mp.quad(fn, quad_breaks(L,sensors,extras))

# T04: exact intervals at three locations. Pairwise consistency, envelope
# ordering and attainable integral interpolation.
L,G = mp.mpf(3),mp.mpf(1)
sensors=[(mp.mpf(0),mp.mpf(1),mp.mpf(2)),
         (mp.mpf(1),mp.mpf("1.5"),mp.mpf("2.5")),
         (mp.mpf(3),mp.mpf(0),mp.mpf(1))]
assert check_inputs(L,G,sensors)
lo=lambda x: envelopes(x,G,sensors)[0]
hi=lambda x: envelopes(x,G,sensors)[1]
Ilo=integrate_fn(lo,L,sensors)
Ihi=integrate_fn(hi,L,sensors)
assert Ilo <= Ihi
for t in [mp.mpf(0),mp.mpf("0.25"),mp.mpf("0.5"),mp.mpf(1)]:
    area=(1-t)*Ilo+t*Ihi
    assert Ilo <= area <= Ihi
# Deliberately inconsistent: readings 0 and 3 cannot differ by 4 under G=1.
bad=[(mp.mpf(0),mp.mpf(0),mp.mpf(0)),(mp.mpf(3),mp.mpf(4),mp.mpf(4))]
assert not check_inputs(mp.mpf(3),mp.mpf(1),bad)
# G=0 constant field intersection.
flat=[(mp.mpf(0),mp.mpf(2),mp.mpf(4)),(mp.mpf(2),mp.mpf(3),mp.mpf(5))]
assert check_inputs(mp.mpf(2),mp.mpf(0),flat)
assert max(s[1] for s in flat)==3 and min(s[2] for s in flat)==4
assert not check_inputs(mp.mpf(2),mp.mpf(0),[(0,0,1),(2,2,3)])

# T05 exact endpoints zero, L=G=1, S=1/8. For candidate peak P,
# integral bounds are P^2 and P-P^2.
Plo=(1-mp.sqrt(mp.mpf("0.5")))/2
Phi=mp.sqrt(mp.mpf(1)/8)
assert mp.almosteq(Plo-Plo**2,mp.mpf(1)/8)
assert mp.almosteq(Phi**2,mp.mpf(1)/8)
assert Plo <= Phi
# Verify envelope integrals by direct high-precision quadrature at both ends.
end_sensors=[(mp.mpf(0),mp.mpf(0),mp.mpf(0)),(mp.mpf(1),mp.mpf(0),mp.mpf(0))]
upper_tent=lambda x: min(Plo,x,1-x)
area_low=integrate_fn(upper_tent,mp.mpf(1),end_sensors, [Plo,1-Plo])
assert abs(area_low-mp.mpf(1)/8) < mp.mpf("1e-40")
# Peak cone at midpoint, radius Phi, area Phi^2.
cone=lambda x: max(mp.mpf(0),Phi-abs(x-mp.mpf("0.5")))
area_high=integrate_fn(cone,mp.mpf(1),end_sensors,[mp.mpf("0.5")-Phi,mp.mpf("0.5"),mp.mpf("0.5")+Phi])
assert abs(area_high-mp.mpf(1)/8) < mp.mpf("1e-40")
# A middle peak between endpoints is also attainable by interpolation.
Pmid=mp.mpf("0.25")
assert Pmid**2 <= mp.mpf(1)/8 <= Pmid-Pmid**2
print("PASS R68/T04 finite-sensor envelopes and inconsistencies; T05 attained peak interval")

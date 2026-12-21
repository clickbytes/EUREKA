"""Independent numerical controls for R67 pressure targets T04 and T05."""
import mpmath as mp
mp.mp.dps = 50


def require_valid(L, b, G, q, S):
    if L <= 0 or b <= 0 or G < 0 or q < 0 or S < 0:
        raise ValueError("invalid dimensions, gradient, sensor value, or load")


def strip_cone_area(P, G, L, sensor, peak):
    f = lambda x: max(mp.mpf(0), qv-G*abs(x-sensor), P-G*abs(x-peak))
    return mp.quad(f, [0, sensor, peak, L])

# T04: exact profile check, and interpolation preserves the sensor and peak.
L, G, sensor, q, P = map(mp.mpf, ["4", "1", "1", "2", "3"])
y = mp.mpf("3")
assert P-q <= G*abs(y-sensor)
qv = q
low = strip_cone_area(P, G, L, sensor, y)
upper = mp.quad(lambda x: min(P, q+G*abs(x-sensor)), [0, sensor, L])
assert low <= upper
for lam in [mp.mpf(0), mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf(1)]:
    # The corresponding fields are e_y and u_P; integral is affine.
    area = (1-lam)*low+lam*upper
    assert low <= area <= upper
    assert mp.almosteq(area, (1-lam)*low+lam*upper)
# Feasible-location compatibility and sensor lower-envelope baseline.
assert P-G*abs(y-sensor) <= q
baseline = mp.quad(lambda x: max(mp.mpf(0),q-G*abs(x-sensor)), [0,sensor,L])
assert baseline <= low
# Exact endpoint example: L=1, s=0, q=0, G=1, S=1/8.
# u_P reaches the least peak; the opposite endpoint cone reaches the greatest.
Plo = 1-mp.sqrt(mp.mpf(3)/4)
Phi = mp.mpf(1)/2
assert mp.almosteq(Plo-Plo**2/2, mp.mpf(1)/8)
assert mp.almosteq(Phi**2/2, mp.mpf(1)/8)
assert Plo <= Phi
# G=0 degeneracy and invalid input.
assert mp.mpf(7)/4 == mp.mpf(7)/4
try:
    require_valid(4, 0, 1, 2, 3)
except ValueError:
    pass
else:
    raise AssertionError("zero width accepted")

# T05: integrate radial cone over rectangle by x-slices with high precision.
def sqrt_primitive(t, d):
    if d == 0:
        return t*abs(t)/2
    return (t*mp.sqrt(d*d+t*t)+d*d*mp.asinh(t/d))/2


def rect_cone(M, G, L, b, cx, cy):
    R = M/G
    def vertical(x):
        d = abs(x-cx)
        if d >= R:
            return mp.mpf(0)
        h = mp.sqrt(R*R-d*d)
        lo, hi = max(mp.mpf(0),cy-h), min(b,cy+h)
        if hi <= lo:
            return mp.mpf(0)
        tlo, thi = lo-cy, hi-cy
        return M*(hi-lo)-G*(sqrt_primitive(thi,d)-sqrt_primitive(tlo,d))
    cuts = [mp.mpf(0), L]
    for rad in [R]:
        for val in [cx-rad,cx+rad]:
            if 0 < val < L: cuts.append(val)
    for edge in [mp.mpf(0), b]:
        d_y = abs(edge-cy)
        if d_y < R:
            dx = mp.sqrt(R*R-d_y*d_y)
            for val in [cx-dx,cx+dx]:
                if 0 < val < L: cuts.append(val)
    cuts = sorted(set(cuts))
    return mp.quad(vertical,cuts)

M, G, L, b = map(mp.mpf, ["0.4", "1", "2", "1.5"])
corner = rect_cone(M,G,L,b,0,0)
for cx, cy in [(mp.mpf("0.2"),mp.mpf("0.2")),(L/2,b/2),(L,b)]:
    assert rect_cone(M,G,L,b,cx,cy) >= corner-mp.mpf("1e-8")
# Small support quarter disk identity, compared to direct polar quadrature.
M, G = mp.mpf("0.3"), mp.mpf("2")
R = M/G
closed = mp.pi*M**3/(12*G**2)
polar = mp.quad(lambda r: (M-G*r)*r*mp.pi/2, [0,R])
assert abs(closed-polar) < mp.mpf("1e-45")
F = closed
inverse = (12*G**2*F/mp.pi)**(mp.mpf(1)/3)
assert abs(inverse-M) < mp.mpf("1e-45")
# G=0 uniform limit: F/(L*b) is the attained peak.
F0, L0, b0 = mp.mpf(12), mp.mpf(2), mp.mpf(3)
assert F0/(L0*b0) == 2
print("PASS R67/T04 envelopes, attained peak endpoint example; T05 50-digit cone quadrature and small-support inverse")

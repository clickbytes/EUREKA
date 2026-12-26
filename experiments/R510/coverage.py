"""Matched Gaussian coverage at the stored upper endpoint, using E-465's pins."""
from math import erf, expm1, inf, log1p, sqrt
from statistics import NormalDist

from check import new, std, hypot


def thresholds(u, v):
    return erf(max(abs(u), abs(v))/sqrt(2))**2, -expm1(-(u*u+v*v)/2)


assert thresholds(0, 0) == (0, 0) and thresholds(inf, 0) == (1, 1)
points = {}
for key, (y, d) in new['runs'].items():
    if not key.startswith('wb0.96:') or ':0.01|' not in key:
        continue
    rate = key.split('|')[-1]
    v = (d-2.513)/hypot(.028, std[rate]['sig']['DH'])
    for sample, mu, sigma in [('PDG', .245, .003), ('LBT', .2458, .0013)]:
        u = (y-mu)/hypot(sigma, std['primat']['sig']['Yp'])
        points[sample + ' ' + key[7:]] = thresholds(u, v)
assert len(points) == 256
for p in (thresholds(1.96, 0)[0], .95):
    k = NormalDist().inv_cdf((1+sqrt(p))/2)
    q = -2*log1p(-p)
    assert abs(thresholds(k, 0)[0]-p) < 1e-12
    assert abs(thresholds(sqrt(q), 0)[1]-p) < 1e-12
    print('coverage', p, 'box', k, 'disk squared radius', q)
    for i in range(2):
        passed = sorted(name for name, pair in points.items() if pair[i] <= p)
        assert len(passed) == ((6, 2) if p == .95 else (2, 0))[i]
        print(('box', 'disk')[i], len(passed), passed)
a, b = [points['PDG '+tag+':0.01|KSW0|q171|nacre'] for tag in ('c0:0.92','c27:0.68')]
lo, hi = max(a[0], b[1]), min(b[0], a[1])
assert a[0] < b[0] < b[1] < a[1]
print("A", a, "B", b, "swap empty because", lo, ">=", hi)
print("PASS matched coverage")

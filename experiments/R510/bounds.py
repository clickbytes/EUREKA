"""Outer correlation bounds with one common signed density response."""
from collections import Counter
from math import hypot, sqrt
from check import load, ellipse, std, new

archive = load(498, 'c986eca7d110bfafe984407c70cfdaa249b9446029446ed5efd398f21ac9a827')
assert archive['standard'] == std
p = std['primat']
parts = archive['theory_parts']
floor = .0002
for field, extra in [('Yp', floor), ('DH', 0.)]:
    var = sum(r[field]**2 for r in parts.values()) + extra**2
    assert abs(var - p['sig'][field]**2) < 1e-14


def extent(a, b, h, d, independent):
    left, right = a*a-h*h-independent**2, b*b-d*d
    assert min(left, right) >= 0
    span = sqrt(left*right)
    return h*d-span, h*d+span


assert extent(1, 1, 0, 0, 0) == (-1, 1)
assert extent(1, 1, 1, -1, 0) == (-1, -1)
assert extent(1, 1, 0, 0, 1) == (0, 0)
for independent in (floor, 0.):
    for sample, mu, sigma in [('PDG', .245, .003), ('LBT', .2458, .0013)]:
        counts = Counter()
        for rate, t in std.items():
            a, b = p['sig']['Yp'], t['sig']['DH']
            sh, sd = hypot(sigma, a), hypot(.028, b)
            h = parts['ombh2']['Yp']
            d = t['dlnDH_dlnombh2']*t['DH']*(.00015/.02230)
            if rate == 'primat':
                assert abs(d-parts['ombh2']['DH']) < 1e-14
            scale = sh*sd
            low, high = (x/scale for x in extent(a, b, h, d, independent))
            assert -1 < -a*b/scale <= low <= high <= a*b/scale < 1
            print(independent, sample, rate, 'unrestricted cap', a*b/scale, 'range', low, high)
            for key, (y, z) in new['runs'].items():
                if not (key.startswith('wb0.96:') and ':0.01|' in key and key.endswith('|'+rate)):
                    continue
                roots = ellipse((y-mu)/sh, (z-2.513)/sd)
                if roots is None or roots[0] > high or roots[1] < low:
                    counts['none'] += 1
                else:
                    status = 'all' if roots[0] <= low and high <= roots[1] else 'some'
                    counts[status] += 1
                    print(status, key, roots)
        print(sample, counts)
        assert counts.total() == 128
        expected = 0 if sample == 'LBT' else 2
        assert counts['all'] == expected
        assert counts['some'] == (0 if independent else expected)
print('PASS covariance bounds')

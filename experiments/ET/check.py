"""Numerical evaluations of exact laws, independent of the symbolic evidence."""
from model import boost, moments, mp, spectrum, transfer

for speed in "0 .9 .99 .999 .99999".split():
    beta = mp.mpf(speed)
    bulk = boost(beta)
    for h in map(mp.mpf, ("0", "1e-14", "1", "1e6")):
        cost = h*(2+h)/(mp.sqrt(bulk**2+h*(2+h))+bulk)
        for energy, impulse, expected in [(cost, 0, bulk*beta/(bulk+cost)),
                                          (bulk*h, bulk*beta*h, beta)]:
            final, velocity = transfer(1, beta, energy, impulse)
            assert abs(final/(1+h)-1) < mp.mpf("1e-30")
            assert abs(velocity-expected) < mp.mpf("1e-30")
    print("Transfer branches PASS", speed)

for temp, speed in [(".01", "0"), ("1", ".999"), ("100", ".99999"), ("1", "-.9")]:
    theta, beta = mp.mpf(temp), mp.mpf(speed)
    bulk = boost(beta)
    r, mean, _ = moments(theta)
    center = abs(mp.atanh(beta))
    end = center+mp.acosh(1+120*theta)
    points = sorted({mp.mpf(0), center, (center+end)/2, end})
    # y=cosh(t). The omitted tail has comoving energy at least 120 kT above rest.
    for power, target in [(0, 1), (-1, r/bulk), (1, bulk*(mean+beta**2*theta))]:
        def integrand(t):
            y = mp.cosh(t)
            return spectrum(y, theta, beta)[0]*y**power*mp.sinh(t)
        error = abs(mp.quad(integrand, points)/target-1)
        print("Spectrum", temp, speed, power, "relative error", mp.nstr(error, 5))
        assert error < mp.mpf("1e-20")

for bad in [(1, 1, 0, 0), (1, 0, -1, 0), (1, 0, 0, 2)]:
    try:
        transfer(*bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print("PASS invalid endpoints")

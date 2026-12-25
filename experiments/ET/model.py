"""Stationary analytical ET model. All SI, except explicitly scaled inputs."""
import argparse
from functools import lru_cache

from mpmath import mp

mp.dps = 40
c = mp.mpf(299792458)
k = mp.mpf("1.380649e-23")
# Rounded nominal scale examples. Each is a separate ideal gas.
masses = {"electron": "9.10938e-31", "proton": "1.67262e-27", "muon": "1.88353e-28"}


def boost(beta):
    if not -1 < beta < 1:
        raise ValueError("Massive receiver requires |beta| < 1")
    return 1/mp.sqrt((1-beta)*(1+beta))


@lru_cache(maxsize=256)
def moments(theta):
    if theta <= 0:
        raise ValueError("Use positive theta. At zero the cold law is a point mass.")
    z = 1/mp.mpf(theta)
    radial_norm = mp.besselk(2, z)
    clock = mp.besselk(1, z)/radial_norm
    return clock, clock+3*theta, theta*radial_norm


def spectrum(y, theta, beta):
    """Lab probability densities per y=E/mc² and per q=|p|/mc at matched points."""
    if y < 1:
        raise ValueError("y must be at least one")
    bulk = boost(beta)
    q = mp.sqrt((y-1)*(y+1))
    norm = moments(theta)[2]
    a = abs(beta)*bulk*q/theta
    # Mean of exp(a mu) over directions, combined with the rest exponential.
    angular = -mp.expm1(-2*a)/(2*a) if a else 1
    minimum = (1+q*q/bulk**2)/(y+abs(beta)*q)
    density = y*q*mp.exp(-bulk*minimum/theta)*angular/(bulk*norm)
    return density, density*q/y


def transfer(rest, beta, energy, impulse_c):
    """Return final rest energy and speed for collinear lab input (ΔE,cΔp)."""
    if rest <= 0:
        raise ValueError("Initial rest energy must be positive")
    bulk = boost(beta)
    plus = bulk*rest*(1+beta)+(energy+impulse_c)
    minus = bulk*rest*(1-beta)+(energy-impulse_c)
    if min(plus, minus) <= 0:
        raise ValueError("Final four-momentum must be future timelike")
    return mp.sqrt(plus*minus), (plus-minus)/(plus+minus)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--species", choices=masses, default="electron")
    parser.add_argument("--count", type=int, default=1000)
    for name, default in [("temperature", "1e10"), ("beta", ".999"), ("volume", "1"),
                          ("cosine", "1"), ("mass", "1"), ("store", "0"),
                          ("energy", "0"), ("impulse", "0"), ("y", "10")]:
        parser.add_argument("--"+name, type=mp.mpf, default=default)
    a = parser.parse_args()
    if min(a.temperature, a.volume, a.count, a.mass) <= 0 or a.store < 0 or abs(a.cosine) > 1:
        parser.error("Require positive T,V,N,M, nonnegative store, |cosine| <= 1")
    unit = mp.mpf(masses[a.species])*c**2
    theta = k*a.temperature/unit
    clock, mean, _ = moments(theta)
    bulk = boost(a.beta)
    wall = a.mass*c**2-a.count*unit*mean-a.store
    if wall < 0:
        parser.error("Energy inventory exceeds whole-box rest energy")
    final, speed = transfer(a.mass*c**2, a.beta, a.energy, c*a.impulse)
    fy, fq = spectrum(a.y, theta, a.beta)
    outputs = {"theta": theta, "lab clock": clock/bulk,
               "gas kinetic J": a.count*unit*(mean-1), "support budget J": wall,
               "pressure Pa": a.count*k*a.temperature/a.volume,
               "ray K (separate blackbody)": a.temperature/(bulk*(1-a.beta*a.cosine)),
               "density per y": fy, "density per q": fq,
               "final mass kg": final/c**2, "final beta": speed}
    for key, value in outputs.items():
        print(key, mp.nstr(value, 16))


if __name__ == "__main__":
    main()

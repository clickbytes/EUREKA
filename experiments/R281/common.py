"""Shared quadratures for R281: Lane-Emden n=3 and the Chandrasekhar balance equation.
Ordinary ODE quadrature (RK4) of the balance equation, as in FR34. No dynamics."""
import math
from functools import lru_cache


def integrate(rhs, x, y, h):
    """RK4 until y[0] changes sign; the zero is located by linear interpolation."""
    while True:
        k1 = rhs(x, y)
        k2 = rhs(x + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
        k3 = rhs(x + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
        k4 = rhs(x + h, [a + h * b for a, b in zip(y, k3)])
        n = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
        if n[0] < 0:
            s = y[0] / (y[0] - n[0])
            return x + s * h, [a + s * (b - a) for a, b in zip(y, n)]
        x, y = x + h, n


@lru_cache(maxsize=None)
def lane_emden(h=1e-3, lam=0.0):
    """theta'' + 2 theta'/xi + theta^3 = lam.  Returns xi1, mass integral and moments.
    I1=int th xi^2, I2=int th^2 xi^2, J4=int th^3 xi^4, kappa = post-Newtonian energy
    coefficient (G=c=rho_c=alpha=1, K=pi)."""
    def rhs(x, v):
        t, m, i1, i2, q, dm, de, j4 = v          # m = int th^3 xi^2, q = int mu r dr
        T = max(t, 0.0)
        mu, dmu, e = 4 * math.pi * m, 4 * math.pi * T**3 * x * x, 3 * math.pi * T
        dr = -q / x**2
        return [-(m - lam * x**3 / 3) / x**2, T**3 * x * x, T * x * x, T * T * x * x, mu * x,
                (e - mu / x) * dmu,
                (-dm / x + mu * dr / x**2 - e * mu / x - mu * mu / (2 * x * x)) * dmu,
                T**3 * x**4]
    x0 = 1e-4
    start = [1 - (1 - lam) * x0**2 / 6, x0**3 / 3, x0**3 / 3, x0**3 / 3,
             4 * math.pi * x0**5 / 15, 0.0, 0.0, x0**5 / 5]
    xi, v = integrate(rhs, x0, start, h)
    _, om, i1, i2, _, _, de, j4 = v
    return dict(xi=xi, om=om, I1=i1, I2=i2, J4=j4,
                kappa=-de / (4 * math.pi * om) ** (7 / 3))


def chandrasekhar_mass(x_c, h=1e-3):
    """Newtonian cold-gas mass over M_* at central relativity parameter x_c."""
    a = 1 / (1 + x_c**2)                       # 1/y_c^2
    def rhs(x, v):
        w, m = v                               # w = Y - sqrt(a)
        Y = w + math.sqrt(a)
        s = max(Y * Y - a, 0.0) ** 1.5
        return [-m / x**2, s * x * x]
    x0 = 1e-4
    s0 = (1 - a) ** 1.5
    _, v = integrate(rhs, x0, [1 - math.sqrt(a) - s0 * x0**2 / 6, s0 * x0**3 / 3], h)
    return v[1] / lane_emden()["om"]


EPS = 5.48579909065e-4 / 2     # m_e/(2 m_u), CODATA 2018


def coefficients():
    """Leading-order deficit 1-M/M_* = a/x^2 + beta*eps*x."""
    s = lane_emden()
    a = 0.75 * s["I2"] * s["xi"] / s["om"] ** 2
    beta = s["kappa"] * s["xi"] * (4 * math.pi * s["om"]) ** (1 / 3) / (2 * math.pi)
    x = (2 * a / (beta * EPS)) ** (1 / 3)
    return dict(s, a=a, beta=beta, x_max=x, deficit=a / x**2 + beta * EPS * x,
                compactness_per_epsx=s["om"] / s["xi"])


HBAR, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11
ME, MU_ = 9.1093837015e-31, 1.66053906660e-27
MSUN = 1.3271244e20 / G


def scales():
    """K, b (rest density = b x^3) and M_* in SI for mu_e=2."""
    mu = 2.0
    b = mu * MU_ * (ME * C / HBAR) ** 3 / (3 * math.pi**2)
    K = (3 * math.pi**2) ** (1 / 3) * HBAR * C / (4 * (mu * MU_) ** (4 / 3))
    Mstar = 4 * math.pi * lane_emden()["om"] * (K / (math.pi * G)) ** 1.5
    return b, K, Mstar

"""R338: black holes and the closure. Exact identities and a quadrature control, no simulation."""
import sympy as sp
from mpmath import mp, mpf, sqrt, quad

# F01. Test scalar with a cosmic drift in a Schwarzschild interior (Jacobson-type solution).
r, M, c = sp.symbols("r M c", positive=True)
f = 1 - 2*M/r
ht = c                                   # d_t phi
hr = sp.simplify(c*sp.diff(2*M*sp.log(r - 2*M) - 2*M*sp.log(r), r))  # phi = c(t + 2M ln f)
grad2 = sp.simplify(-ht**2/f + f*hr**2)
assert sp.simplify(sp.diff(r**2*f*hr, r)) == 0                      # wave equation
assert sp.simplify(grad2*r**2 + c**2*(2*M + r)*(4*M**2 + r**2)/r) == 0
assert sp.limit(grad2*r**2*r, r, 0) == -8*M**3*c**2                  # ~1/r: logarithm

# F03. Painleve-Gullstand slices (flat, lapse 1): local trace equation and flux at r=0.
beta = sp.sqrt(2*M/r)                    # infall speed, dr/dT = -beta
theta = -sp.diff(r**2*beta, r)/r**2
assert sp.simplify(-beta*sp.diff(theta, r) + theta**2) == 0
flux = sp.simplify(4*sp.pi*r**2*(-beta*theta))
assert sp.simplify(flux - 12*sp.pi*M) == 0                           # independent of r
assert sp.simplify(flux - sp.Rational(3, 2)*(8*sp.pi)*M) == 0        # = (3/2) kappa M

# F02. a^3 R split.
t, k = sp.symbols("t k", positive=True)
a = sp.Function("a")(t)
R = 6*(a.diff(t, 2)/a + (a.diff(t)/a)**2 + k/a**2)
assert sp.simplify(a**3*R - 6*((a**2*a.diff(t)).diff(t) + a*(k - a.diff(t)**2))) == 0

# F02. Retuning the history of R336. beta(a_t) = J/(Omega_m T/2); closure with holes is beta = b.
mp.dps = 12
Om, Or = mpf("0.315"), mpf("9.2e-5")
C, Rr = 3*Om, 3*Or

def JT(at, k):
    rb = 3*(1 + k - Om - Or)*(1 + at**-6)
    g = lambda x: C/(3*x) + Rr/(3*x*x) + x*x*rb/(1 + (x/at)**6)/3 - k
    lo, hi = at, 10*C/(3*k)
    for _ in range(50):
        m = (lo + hi)/2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    A = lo
    def integ(w):
        def h(s):
            if s == 0:
                return mpf(0)
            x = A*(1 - s*s); v = sqrt(abs(g(x)))
            return 2*A*s*w(x, v)/v
        return 2*quad(h, [0, mpf("0.01"), mpf("0.5"), mpf("0.99"), 1], maxdegree=5)
    return integ(lambda x, v: x*(k - v*v)), integ(lambda x, v: 1)

def beta_of(at, k):
    J, T = JT(mpf(at), mpf(k))
    return J/(Om*T/2)

# roots a_t(b) bracketed to 1 per cent
for k_, b, at in [("0.001", "0", "10.17"), ("0.001", "0.5", "8.443"), ("0.001", "0.99", "2.987"),
                  ("0.0031", "0", "6.191"), ("0.0031", "0.5", "5.157"), ("0.0031", "0.9", "3.419"),
                  ("0.0031", "0.99", "1.93")]:
    at = mpf(at); b = mpf(b)
    assert beta_of(at*mpf("0.99"), k_) > b > beta_of(at*mpf("1.01"), k_)
assert beta_of("1.64", "0.001") > mpf("0.99")
assert beta_of("1.64", "0.0031") > mpf("0.99")
# negative control: keeping the history tuned without holes does not close with b = 0.5
assert abs(beta_of("10.17", "0.001") - mpf("0.5")) > mpf("0.4")
print("PASS R338")

"""R432: leftover Z_N potential, coordinator's own check of the review. Small ODE used as a numerical control only."""
import math
N, Om, Ov = 10, 0.3, 0.7
rho = 2.8e-11                      # dark energy, eV^4
C = 1.6e43                         # |C m_H^4| of R426, eV^4
VN = lambda d: C*d**N*2**(2-N)/((N-1)*(N-2))
d0 = 3.1e-6
slope = N*VN(d0)/rho               # leftover force / dark energy slope
curv = N*N*VN(d0)/rho*3*Ov         # curvature / H0^2, f = reduced Planck mass
assert 2e-5 < slope < 5e-5 and 3e-4 < curv < 9e-4
dt = d0*(1/slope)**(1/N)           # delta that gives N V_N = rho_DE
assert 8e-6 < dt < 1e-5 and abs(N*N*VN(dt)/rho*3*Ov - 21) < .1
vmax = math.sqrt(4*3*Ov/N)         # energy bound from rest: phi'^2 <= 4 V_N
assert abs(vmax - .917) < .001


def today(psi, steps=20000):
    """theta'/H0 today, from rest at a = 0.01; V = V_N cos(N theta), psi = N theta from the maximum; background fixed."""
    H = lambda x: math.sqrt(Om*math.exp(-3*x)+Ov)
    f = lambda x, t, u: (u/H(x), (-3*H(x)*u + 3*Ov*math.sin(N*t))/H(x))
    x, t, u = math.log(.01), psi/N, 0.
    h = -x/steps
    for _ in range(steps):
        a = f(x, t, u); b = f(x+h/2, t+h/2*a[0], u+h/2*a[1])
        c = f(x+h/2, t+h/2*b[0], u+h/2*b[1]); e = f(x+h, t+h*c[0], u+h*c[1])
        t += h/6*(a[0]+2*b[0]+2*c[0]+e[0]); u += h/6*(a[1]+2*b[1]+2*c[1]+e[1]); x += h
    return u


v = {p: today(p) for p in (.1, .5, 1., 1.5, 2., 3.)}
assert all(abs(u) < vmax for u in v.values())
assert abs(today(.5, 40000) - v[.5]) < 1e-6
# shift k of copy 0's own mass term leaves about k eps^2 v^2 cos(theta) uncancelled
k = rho/((156e6)**2*(246e9)**2)
assert 1e-50 < k < 4e-50
# free fall (|d| < 3.5e-6, R426 has 2.2e-6 at d0) limits delta*sin(theta); drift at theta' = 0.5 H0
ds = d0*3.5/2.2
drift = 7/9*ds/2*.5*7.16e-11
assert abs(drift - 6.9e-17) < 1e-18 and ds/dt < 1   # needs sin(theta) below about 0.55
# nine copies at T' = r T against Delta N_eff < 0.3 (g* = 10.75, photons + e+- + nu; each copy like ours)
r = (0.3/(9*10.75/1.75))**.25
assert abs(r - .27) < .005
if __name__ == "__main__":
    print(f"slope {slope:.1e} curvature {curv:.1e} H0^2; tuned delta {dt:.2e}; vmax {vmax:.3f}", {p: round(u, 3) for p, u in v.items()}, f"k {k:.1e} r {r:.3f}")
    print("PASS R432")

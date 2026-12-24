"""R324: exact identities for the closure with shear and lumps. No cosmology is simulated."""
import mpmath as mp
import sympy as sp

t, x, y, z = X = sp.symbols('t x y z')
N, A, B, C = [sp.Function(n)(t, x) for n in 'NABC']

# F01: general diagonal inhomogeneous metric with lapse, signature (-+++)
g = sp.diag(-N**2, A**2, B**2, C**2)
gi = sp.diag(*[1 / g[i, i] for i in range(4)])
G = [[[sum(gi[a, d] * (g[d, b].diff(X[c]) + g[d, c].diff(X[b]) - g[b, c].diff(X[d]))
           for d in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]

def Ric(b, c):
    return sum(G[a][b][c].diff(X[a]) - G[a][b][a].diff(X[c])
               + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(4))
               for a in range(4))

Rsp = sum(gi[i, i] * Ric(i, i) for i in (1, 2, 3))          # h^ij R_ij
R = gi[0, 0] * Ric(0, 0) + Rsp
# spatial curvature of h = diag(A^2,B^2,C^2), functions of x only
R3 = -2 * (B.diff(x, 2) / B + C.diff(x, 2) / C + B.diff(x) * C.diff(x) / (B * C)
           - A.diff(x) / A * (B.diff(x) / B + C.diff(x) / C)) / A**2
Hs = [f.diff(t) / (N * f) for f in (A, B, C)]
th = sum(Hs)
S = sum((h - th / 3)**2 for h in Hs)                         # sigma_ij sigma^ij = 2 sigma^2
D2N = (B * C * N.diff(x) / A).diff(x) / (A * B * C)
thdot = th.diff(t) / N
assert sp.simplify(R - (R3 + 2 * thdot + sp.Rational(4, 3) * th**2 + S - 2 * D2N / N)) == 0
assert sp.simplify(Rsp - (thdot + th**2 + R3 - D2N / N)) == 0   # no shear term here
# volume form: the first two terms are a time derivative, the lapse term a divergence
sh = A * B * C
assert sp.simplify(N * sh * (thdot + th**2) - (sh * th).diff(t)) == 0
assert sp.simplify(sh * D2N - (B * C * N.diff(x) / A).diff(x)) == 0

# F01: h^ij R_ij = kappa (3/2)(rho-p) + 3 Lambda, Lambda = kappa<-rho+3p>/4
r, p, kap = sp.symbols('rho p kappa')
assert sp.expand(sp.Rational(3, 2) * (r - p) + 3 * (-r + 3 * p) / 4 - sp.Rational(3, 4) * (r + p)) == 0

# F02: Kasner: vacuum, flat, R=0, integrand zero, end term zero
q = sp.symbols('q')
P = [-q / (1 + q + q**2), q * (q + 1) / (1 + q + q**2), (1 + q) / (1 + q + q**2)]
assert sp.simplify(sum(P) - 1) == 0 and sp.simplify(sum(i**2 for i in P) - 1) == 0
thK = 1 / t
SK = sum((i / t - 1 / (3 * t))**2 for i in P)
assert sp.simplify(SK - sp.Rational(2, 3) / t**2) == 0
assert sp.simplify(2 * thK.diff(t) + sp.Rational(4, 3) * thK**2 + SK) == 0
assert sp.simplify(sp.Rational(2, 3) * thK**2 - SK) == 0
assert sp.diff(t, t) == 1          # V = t: Vdot is the same at both cuts

# F02: exact Bianchi I dust, Lambda=-L, kappa=1: V = c + Am cos(n t)
L, M, s = sp.symbols('L M s', positive=True)
n = sp.sqrt(3 * L)
c = M / (2 * L)
Am = sp.sqrt(c**2 + s**2 / (2 * L))
V = c + Am * sp.cos(n * t)
assert sp.simplify(V.diff(t)**2 - (sp.Rational(3, 2) * s**2 + 3 * M * V - 3 * L * V**2)) == 0
assert sp.simplify(V.diff(t, 2) - (sp.Rational(3, 2) * M - 3 * L * V)) == 0
# full history, cos(al)=c/Am, x0=pi-al: closure L = <rho>/4 means 2 sin al + x0 cos al = 0
al, xx = sp.symbols('alpha xx')
x0 = sp.pi - al
intV = sp.integrate(sp.cos(xx) + sp.cos(al), (xx, -x0, x0))          # in units Am/n
assert sp.simplify(intV - 2 * (sp.sin(al) + x0 * sp.cos(al))) == 0
gap = sp.lambdify(al, 2 * sp.sin(al) + x0 * sp.cos(al), 'mpmath')
# proof: both terms are >= 0 on [0, pi/2] and do not vanish together; spot values:
assert all(gap(mp.pi / 2 * i / 200) > 0 for i in range(201))

# negative control (necessity of the end condition): the same flat sheared dust,
# cut while still expanding, DOES satisfy the closure
mp.mp.dps = 30
a0 = mp.pi / 3
X0 = mp.pi - a0
V1 = lambda u: mp.cos(u) + mp.cos(a0)                               # Am = 1
xc = mp.findroot(lambda u: mp.sin(u) + mp.sin(X0) + (u + X0) * mp.cos(a0) / 2, (-1.5, -0.3),
                 solver='anderson')
assert -X0 < xc < 0 and -mp.sin(xc) > 0                             # expanding at the cut
# <V> = c/2 is the closure L = <rho>/4
assert abs(mp.quad(V1, [-X0, xc]) / (xc + X0) - mp.cos(a0) / 2) < 1e-20

# the cut witness satisfies the full identity <3R> = (3/4)<rho+p> - [Theta]/V4
# (N=1, kappa=1; Theta = int sqrt(h) theta = Vdot, V4 = int V dt, rho = M/V)
V4 = mp.quad(V1, [-X0, xc])
rho_av = mp.mpf(1) / 3 * (xc + X0) / V4
end = (-mp.sin(xc) - mp.sin(X0)) / V4
assert abs(rho_av - mp.mpf(4) / 3) < 1e-20 and abs(end - 1) < 1e-20
assert abs(mp.mpf(3) / 4 * rho_av - end) < 1e-20                   # <3R> = 0

# F01 check on the closed dust root of R321 (k=1, a_max=1, M=3(1+u)):
# the new identity says 6<a>_t = (3/4) M, that is <a>_t = 3(1+u)/8
def Y(a, u):
    return mp.sqrt(a * (1 - a) * (u * a**2 + u * a + 1 + u))
u = mp.findroot(lambda u: mp.quad(lambda a: Y(a, u), [0, 1]) - mp.quad(lambda a: a**2 / Y(a, u), [0, 1]), 0.9)
mean_a = mp.quad(lambda a: a**2 / Y(a, u), [0, 1]) / mp.quad(lambda a: a / Y(a, u), [0, 1])
assert abs(u - mp.mpf('0.9380036')) < 1e-6 and abs(mean_a - 3 * (1 + u) / 8) < 1e-12
# negative control: off the closure root it fails
assert abs(mp.quad(lambda a: a**2 / Y(a, 0.3), [0, 1]) / mp.quad(lambda a: a / Y(a, 0.3), [0, 1])
           - mp.mpf(3) * 1.3 / 8) > 0.05

print("cut witness x_c =", mp.nstr(xc, 8), " u* =", mp.nstr(u, 8), " <a> =", mp.nstr(mean_a, 8))
print("PASS R324")

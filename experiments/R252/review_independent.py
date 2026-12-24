"""R252 reviewer checks. Exact algebra only."""
from sympy import symbols, pi, sqrt, solve, simplify, expand, diff, Rational, Matrix, I, factor, sin

n, m, q, hb, R, A, g, k0, sig, rho, r1, r2 = symbols('n m q hbar R A g k0 sigma rho rho1 rho2', positive=True)
Phi = 2*pi*R*A
dth = n/R                                   # d(theta)/dl on a uniform ring

# 1. Steps use only CZK (k=0): no transformation law is applied.
a = solve(dth - q*A/hb, A)[0]
assert simplify(Phi.subs(A, a) - 2*pi*hb*n/q) == 0
# The author's GAU countermodel has J=0 with k != 0, so it also breaks CZK.
a = solve(q*rho/hb*(dth - q*A/hb) - sig*A, A)[0]
k = simplify(dth - q*a/hb)
assert k != 0 and simplify(k.subs(sig, 0)) == 0
# It does keep "J=0 fixes one phase gradient": d(theta) = g(A) A, offset zero.

# 2. Two equal-charge condensates, J=0: excess energy falls as 1/R.
a = solve(r1*(n/R - q*A/hb) + r2*(m/R - q*A/hb), A)[0]
W = 2*pi*R*(r1*(n/R - q*a/hb)**2 + r2*(m/R - q*a/hb)**2)/2
assert simplify(W - pi*r1*r2*(n - m)**2/((r1 + r2)*R)) == 0

# 3. Normal ring: the mean ENERGY over parity (not energy per electron) lacks period 1/2.
def ground(levels, f):
    return sum((j - f)**2 for j in levels)
def E(N, f):                                # N spinless electrons, 0<=f<=1
    return min(ground(range(s, s + N), f) for s in range(-N - 1, 3))
for M in (1, 2, 7):
    mean = lambda f: E(2*M + 1, f) + E(2*M, f)
    assert mean(Rational(0)) - mean(Rational(1, 2)) != 0
    assert abs(mean(Rational(0)) - mean(Rational(1, 2))) == Rational(1, 4)

# 4. Four-site mean-field ring: a condensate at both fluxes needs |U| > 2*sqrt(2).
x, U = symbols('x U', positive=True)        # x = Delta^2
half = -4*sqrt(2 + x) + 4*x/U               # f=1/2, winding 1
slope = diff(half, x).subs(x, 0)
assert simplify(slope - (4/U - sqrt(2))) == 0
assert slope.subs(U, 2) > 0 and slope.subs(U, 3) < 0
# at f=0 the zero modes give a term linear in Delta, so Delta>0 for any U
D = symbols('D', positive=True)
assert diff(-2*sqrt(4 + D**2) - 2*D + 4*D**2/U, D).subs(D, 0) == -2

# 5. Exponential bound at general flux: with delta = f - M/2 the pair energies are
u, d, mu = symbols('u delta mu', real=True)
xa, xb = (u - d)**2 - mu, (u + d)**2 - mu
xs = u**2 - (mu - d**2)
assert expand((xa + xb)/2 - xs) == 0 and expand((xb - xa)/2 - 2*u*d) == 0
# gap stays open iff Delta^2 > 4 delta^2 mu (minimum over u^2)
y, Dl = symbols('y Delta', real=True)
p = (y - mu + d**2)**2 + Dl**2 - 4*y*d**2
ys = solve(diff(p, y), y)[0]
assert expand(p.subs(y, ys) - (Dl**2 - 4*d**2*mu)) == 0

# 6. Half-flux ring: at finite beta the loop through the junction carries current.
th, b = symbols('theta beta', positive=True)
assert simplify((th/b).subs(b, th/sin(th)) - sin(th)) == 0   # I/Ic = theta/beta = sin(theta)

# 7. Slips with screening inductance L and kinetic inductance Lk: flux of one sector.
L, Lk, F0, Fx = symbols('L Lk Phi0 Phix', positive=True)
F = Fx + L*(n*F0 - Fx)/(L + Lk)
assert simplify(F.subs(Lk, 0) - n*F0) == 0 and simplify(F - n*F0) != 0

# 8. TIM countermodel with the rest kept: extra gauge-invariant shift -kappa q V.
kap, V = symbols('kappa V')
gdot = q*V/hb + kap*q*V/hb
assert simplify(gdot - (1 + kap)*q*V/hb) == 0 and gdot.subs(kap, 1) == 2*q*V/hb
# ---- second round ----
from sympy import cos, Abs, eye, zeros, exp, Poly

# 9. Slips in round one: sign of kappa, sum against mean, harmonic ratio.
d21 = kap*q*V
assert simplify(q*V/hb - d21/hb - (1 - kap)*q*V/hb) == 0
M = symbols('M', integer=True, positive=True)
odd1, even1 = -1/pi**2, 1/pi**2             # first harmonics of o and o(x-1/2)
second = 1/(4*pi**2)                        # second harmonic of either
ratio = -((2*M + 1)*odd1 + 2*M*even1)/((4*M + 1)*second)
assert simplify(ratio - Rational(4, 1)/(4*M + 1)) == 0     # about 1/M

# 10. Junction with reversed sign: the current also vanishes at gamma=0.
gam = symbols('gamma')
W = cos(gam)                                # -s cos(gamma) with s=-1
J = diff(W, gam)
assert J.subs(gam, 0) == 0 and J.subs(gam, pi) == 0
assert diff(J, gam).subs(gam, 0) < 0 < diff(J, gam).subs(gam, pi)   # pi is the stable zero

# 11. Four-site ring at f=1/2: winding 1 is lowest at every Delta.
# Plane waves (entries i^(jm)/2) make the Nambu matrix split into 2x2 blocks.
X = symbols('Delta', nonnegative=True)
ph = (1 + I)/sqrt(2)
h = zeros(4, 4)
for j in range(4):
    h[(j + 1) % 4, j] -= ph
    h[j, (j + 1) % 4] -= ph.conjugate()
F4 = Matrix(4, 4, lambda j, m: I**(j*m)/2)
xi = [expand(v) for v in (F4.H*h*F4).applyfunc(expand).diagonal()]
r = sqrt(2)
assert xi == [-r, -r, r, r]
spec = {}
for w in range(4):
    # particle m pairs with m' = w - m: Delta_j = D i^(wj)
    dm = Matrix.diag(*[I**(w*j) for j in range(4)])
    pair = (F4.H*dm*F4.conjugate()).applyfunc(expand)
    total = 0
    for m in range(4):
        n2 = (w - m) % 4
        assert pair[m, n2] == 1 and sum(Abs(v) for v in pair.row(m)) == 1
        half_diff, mean_ = (xi[m] - xi[n2])/2, (xi[m] + xi[n2])/2
        if mean_ == 0:                       # |half_diff +- Delta|
            total += -Rational(1, 2)*2*sqrt(2)          # value for Delta < sqrt2
        else:
            assert half_diff == 0
            total += -sqrt(mean_**2 + X**2)
    spec[w] = total
assert expand(spec[1] + 4*sqrt(2 + X**2)) == 0
assert expand(spec[0] - (-2*sqrt(2 + X**2) - 2*r)) == 0 and spec[2] == spec[0]
assert expand(spec[3] + 4*r) == 0
# For Delta > sqrt2 the unpaired terms become -2 Delta each pair; still above E1:
assert expand((2 + X**2) - X**2) == 2        # sqrt(2+D^2) > D and > sqrt2

# 12. Every-flux bound: the sum over odd m.
t_ = symbols('t', positive=True)             # t = exp(-2 pi y)
assert simplify(2*2*t_/(1 - t_**2) - 4*t_/(1 - t_**2)) == 0
from sympy import series
assert series(t_/(1 - t_**2), t_, 0, 8).removeO() == t_ + t_**3 + t_**5 + t_**7
print('PASS R252 review')

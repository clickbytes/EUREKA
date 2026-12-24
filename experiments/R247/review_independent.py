"""Independent reviewer checks for R247 (FR29). Exact arithmetic/symbolics only."""
from sympy import (Matrix, Rational as R, cos, diff, exp, integrate, oo, pi, simplify,
                   sin, sqrt, symbols, zeros)

t, x, y, th, E = symbols("t x y th E", real=True)
v, D, w = symbols("v D w", positive=True)

# 1. F01 Fourier step, Gaussian instance: tr(S Hess rho - ...) != 0 for any sym S != 0
a, b, c = symbols("a b c")
rho = exp(-(x**2 + x*y + y**2))
S = Matrix([[a, b], [b, c]])
L = sum(S[i, j]*diff(rho, (x, y)[i], (x, y)[j]) for i in range(2) for j in range(2))
poly = simplify(L/rho).as_poly(x, y)
from sympy import solve
assert solve(poly.coeffs(), [a, b, c], dict=True) == [{a: 0, b: 0, c: 0}]

# 2. Ito form, every potential, d=2: D(y) not constant, M != D, yet sym M = D and stationary
V = x**2 + x*y + 2*y**2 + x**4 + y**3*x/7          # generic potential, kT = 1
r = exp(-V)
Dm = Matrix([[3, sin(y)], [sin(y), 3]])
M = Matrix([[3, 0], [2*sin(y), 3]])
F = Matrix([-diff(V, x), -diff(V, y)])
J = [(M*F)[i]*r - diff(Dm[i, 0]*r, x) - diff(Dm[i, 1]*r, y) for i in range(2)]
assert simplify((diff(J[0], x) + diff(J[1], y))/r) == 0
assert (M + M.T)/2 == Dm and M != Dm

# 3. F02 "beta times dC/dt only if w is constant" is false for one pair.
# Unit-mass oscillator, weight g(H)=(1+H)exp(-H): response sin(wt)/w, C=<x^2>cos(wt)
g = (1 + E)*exp(-E)
mean_H = integrate(E*g, (E, 0, oo))/integrate(g, (E, 0, oo))
assert mean_H == R(3, 2)
C = mean_H/w**2*cos(w*t)
assert simplify(sin(w*t)/w + diff(C, t)/mean_H) == 0
assert simplify(-diff(g, E)/g - E/(1 + E)) == 0        # w(H) not constant

# 4. Two temperatures, EQUAL frequencies: a single beta exists for A=B=x1+x2
b1, b2 = symbols("b1 b2", positive=True)
C2 = cos(w*t)*(1/b1 + 1/b2)/w**2
beta = 2/(1/b1 + 1/b2)
assert simplify(2*sin(w*t)/w + beta*diff(C2, t)) == 0

# 5. Uniform driven circle (kT=1, M=D), uniform (canonical, H=const) density,
# A = sin th, B = cos th. Matched force adds drift f*D*cos th.
rho0 = 1/(2*pi)
src = -diff(D*cos(th)*rho0, th)                        # = D sin th / 2 pi
evolved = D*exp(-D*t)*sin(th - v*t)/(2*pi)
assert simplify(diff(evolved, t) + v*diff(evolved, th) - D*diff(evolved, th, 2)) == 0
assert simplify(evolved.subs(t, 0) - src) == 0
chi = integrate((cos(th)*evolved).expand(trig=True), (th, 0, 2*pi))
# <cos(th0+vt+W) sin th0>, <cos W> = exp(-Dt)
Cp = exp(-D*t)*integrate((cos(th + v*t)*sin(th)*rho0).expand(trig=True), (th, 0, 2*pi))
gap = simplify(-diff(Cp, t) - chi)
assert simplify(gap - v*exp(-D*t)*cos(v*t)/2) == 0     # fails for every v != 0
assert gap.subs(v, 0) == 0

# 6. Quantum S = hbar coth chi'' at omega=0: two levels, A = sigma_z
p = R(3, 4)
static_S_weight = 1 - (2*p - 1)**2                      # variance, weight of delta(omega)
static_chi = 0                                          # [sz(t), sz] = 0
assert static_S_weight != 0 and static_chi == 0

# 7. One-oscillator bath with general coupling lam = c/(m w^2): drift of v after a kick
M0, m, lam = symbols("M0 m lam", positive=True)
drift = 1/(M0 + m*lam**2)
assert simplify(drift.subs(lam, 1) - 1/(M0 + m)) == 0
assert simplify(drift - 1/(M0 + m)) != 0
# Lagrangian check of the zero mode (x, q) = (1, lam)
k = m*w**2
K = Matrix([[k*lam**2, -k*lam], [-k*lam, k]])
assert K*Matrix([1, lam]) == zeros(2, 1)
mode = Matrix([1, lam]); mass = Matrix.diag(M0, m)
v0 = Matrix([1/M0, 0])                                  # unit momentum kick on x
assert simplify((mode.T*mass*v0)[0]/(mode.T*mass*mode)[0] - drift) == 0

# 8. Driven ring: v and D by a Poisson-equation route (independent of the eigenvalue)
def ring(w1, w2, h):                                    # h = exp(f/2), rational
    moves = {0: [(w1*h, 1), (w2/h, -1)], 1: [(w2*h, 1), (w1/h, -1)]}
    out = [sum(k for k, _ in moves[i]) for i in (0, 1)]
    pi0 = [out[1]/(out[0]+out[1]), out[0]/(out[0]+out[1])]
    u = [sum(k*d for k, d in moves[i]) for i in (0, 1)]
    vel = pi0[0]*u[0] + pi0[1]*u[1]
    dg = (vel - u[0])/out[0]                            # g1-g0
    var = sum(pi0[i]*k*(d + (dg if i == 0 else -dg))**2 for i in (0, 1) for k, d in moves[i])
    return vel, var/2
w1, w2, h = R(1), R(3), R(2)
hh = symbols("hh", positive=True)
vh = ring(w1, w2, hh)[0]
dvdf = (diff(vh, hh)*hh/2).subs(hh, h)
vel, Dif = ring(w1, w2, h)
sh2 = ((h - 1/h)/2)**2
ch2 = ((h + 1/h)/2)**2
q = w1*w2/(w1+w2)**2
assert simplify(Dif/dvdf - (1 + (2 - 4*q)*sh2)/ch2) == 0 and Dif != dvdf

# 9. Kink-free countermodel to "drift linear": V=sqrt(1+x^2) has |F|<1
u_extra = lambda f: (f**2 - 1)**3 if abs(f) > 1 else 0  # C^2, zero on the sampled range
F_s = -diff(sqrt(1 + x**2), x)
assert simplify(1 - F_s**2 - 1/(1 + x**2)) == 0 and u_extra(2) != 0

# 10. Toyabe numbers, independently: J = (k L^2/2) lam wc/(wc+2 lam)
e = R(1175, 10)*R(4608, 10000)**2/2
J = [float(e*n*R(2761, 100)/(R(2761, 100) + 2*n)) for n in range(1, 5)]
assert [round(z, 1) for z in J] == [11.6, 21.8, 30.7, 38.7]

# ---- Second round ----
# 11. Weight (1+H)exp(-H): linear observables share beta_eff=2/3, quadratic ones do not
mom = lambda n: integrate(E**n*g, (E, 0, oo))          # int H^n (1+H) e^-H dH
wmom = lambda n: integrate(E**n*(-diff(g, E)), (E, 0, oo))   # same with w(H) inserted
assert wmom(1)/mom(1) == R(2, 3)                       # pairs linear in x, p
assert wmom(2)/mom(2) == R(3, 4)                       # pair x^2, x^2

# 12. Equal barriers, lattice ring (the model of F04), A=sin kn, B=cos kn, at t=0+
N, pp, qq = 5, R(3), R(1)                              # hop rates right, left
k5 = 2*pi/N
A_ = [sin(k5*n) for n in range(N)]
B_ = [cos(k5*n) for n in range(N)]
resp = sum(pp*(A_[(n+1) % N]-A_[n])/2*(B_[(n+1) % N]-B_[n])
           - qq*(A_[(n-1) % N]-A_[n])/2*(B_[(n-1) % N]-B_[n]) for n in range(N))/N
minus_dC = -sum((pp*(B_[(n+1) % N]-B_[n]) + qq*(B_[(n-1) % N]-B_[n]))*A_[n]
                for n in range(N))/N
assert abs(resp.evalf(30)) < 1e-25
assert abs((minus_dC - (pp - qq)*sin(k5)/2).evalf(30)) < 1e-25 and pp != qq

print("PASS R247 review")

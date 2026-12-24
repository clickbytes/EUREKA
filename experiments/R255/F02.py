"""R255 F02 exact checks: scaling relations and countermodels."""
import sympy as sp

a, D_, nu, eta, gap, x, h, s, r = sp.symbols("alpha Delta nu eta gap x h s r")
beta = 2 - a - D_
gamma = 2*D_ + a - 2
delta = D_/beta
assert sp.simplify(a + 2*beta + gamma - 2) == 0
assert sp.simplify(gamma - beta*(delta - 1)) == 0
assert sp.simplify((2 - a)/D_ - 1 - 1/delta) == 0
assert sp.simplify(a + beta + gamma - 2) != 0                 # control

# Fisher: power of xi from the radial integral, D cancels
D = sp.symbols("D")
assert sp.expand(D - (D - 2 + eta) - (2 - eta)) == 0

R = sp.Rational
mf = dict(al=0, be=R(1, 2), ga=1, de=3, nu=R(1, 2), et=0)
assert mf["al"] + 2*mf["be"] + mf["ga"] == 2
assert mf["ga"] == mf["be"]*(mf["de"] - 1) == mf["nu"]*(2 - mf["et"])
assert [d for d in range(1, 12) if 2 - mf["al"] == d*mf["nu"]] == [4]

# SHF countermodel for Widom, t > 0 for gamma
A = (R(1, 4), 1, 5)
B = (R(1, 2), 2, 5)
for be, ga, de in (A, B):
    assert ga == be*(de - 1)
be, ga, de = min(A[0], B[0]), max(A[1], B[1]), max(A[2], B[2])
assert (be, ga, de) == (R(1, 4), 2, 5) and ga != be*(de - 1)
# strict Rushbrooke from an added singular heat capacity
tau = sp.Symbol("tau", positive=True)
assert sp.diff(-tau**R(3, 2), tau, 2) < 0 and R(1, 2) + 1 + 1 == R(5, 2)

# CVX countermodel
hf = sp.Symbol("hf", positive=True)
gg = -hf*tau**R(1, 4) - hf**2/(2*tau)
M = sp.limit(-sp.diff(gg, hf), hf, 0)
chi = -sp.diff(gg, hf, 2)
assert M == tau**R(1, 4) and chi == 1/tau
assert sp.limit(-sp.diff(gg, tau, 2), hf, 0) == 0              # C_H -> 0
assert (0 - sp.diff(M, tau)**2/chi).is_negative                # C_M < 0
assert 0 + 2*R(1, 4) + 1 < 2

# NZA countermodel
X = sp.Symbol("X", real=True)
P = (1 + X**4)**R(1, 3)
assert sp.diff(P, X, 2).subs(X, 0) == 0
d2 = sp.factor(sp.diff(P, X, 2))
assert sp.simplify(d2 - R(4, 3)*X**2*(3*(1 + X**4) - R(8, 3)*X**4)*(1 + X**4)**R(-5, 3)) == 0

# CRF countermodel
pairs = [(1, R(1, 4)), (R(1, 2), 0)]
g_tot = max(n*(2 - e) for n, e in pairs)
assert g_tot == R(7, 4) != max(n for n, _ in pairs)*(2 - min(e for _, e in pairs))

# FDT countermodel: G = 1/(r+q^2)^2 has a finite integral, response 1/r
q, rr = sp.symbols("q r", positive=True)
G = 1/(rr + q**2)**2
assert G.subs(q, 0) == rr**-2 and G.subs(rr, 0)*q**4 == 1      # eta = -2
assert R(1, 2)*(2 - (-2)) == 2 != 1

# HSC countermodel
assert 2 - 0 != 5*R(1, 2)
print("ok F02")

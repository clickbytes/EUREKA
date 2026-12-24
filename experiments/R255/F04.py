"""R255 F04 checks: exact recursions, fixed points, countermodels."""
import sympy as sp
from mpmath import mp, mpf, log, cosh, tanh, atanh, findroot, diff

mp.dps = 40

# 1D chain
w = sp.Symbol("w", positive=True)
th = (1 - w)/(1 + w)
wp = sp.factor((1 - th**2)/(1 + th**2))
assert sp.simplify(wp - 2*w/(1 + w**2)) == 0
assert sp.diff(wp, w).subs(w, 0) == 2

# diamond: exact decimation from the spin sum
K = sp.Symbol("K", real=True)
z = sp.Symbol("z", positive=True)


def bond_sum(s1, s2):                       # one two-step chain, z = e^K
    return sum(z**(s*(s1 + s2)) for s in (1, -1))


ratio = sp.factor(bond_sum(1, 1)**2/bond_sum(1, -1)**2)      # e^{2K'}
assert sp.simplify(ratio - ((z**2 + z**-2)/2)**2) == 0       # K' = ln cosh 2K
assert sp.expand((z**4 - 2*z**3 + 1) - (z - 1)*(z**3 - z**2 - z - 1)) == 0

R2 = lambda x: log(cosh(2*x))
zs = findroot(lambda y: y**3 - y**2 - y - 1, mpf("1.8"))
Ks = log(zs)
assert abs(R2(Ks) - Ks) < mpf("1e-35")
lam = diff(R2, Ks)
assert abs(lam - 2*(zs**4 - 1)/(zs**4 + 1)) < mpf("1e-30")
assert mpf("1.678") < lam < mpf("1.680")
assert abs(R2(-Ks) - Ks) < mpf("1e-35") and abs(diff(R2, -Ks) + lam) < mpf("1e-30")
assert mpf("2.67") < log(4)/log(lam) < mpf("2.69")

# TSV countermodel: antiferro bond beside two chains
assert mpf("0.60") < Ks < log(2)
kmin = lambda s: -s*atanh(s) - log(1 - s*s)/2
assert kmin(mpf("0.001")) > -Ks > kmin(1 - mpf("1e-12"))
s0 = findroot(lambda s: kmin(s) + Ks, (mpf("0.5"), mpf("0.999999")), solver="anderson")
J2 = mpf(1)
J1, b0 = 2*J2*s0, atanh(s0)/(2*J2)
KX = lambda b: -J1*b + log(cosh(2*J2*b))
assert abs(KX(b0) + Ks) < mpf("1e-30") and abs(diff(KX, b0)) < mpf("1e-30")
assert diff(KX, b0, 2) > 0
u = lambda e: R2(KX(b0 + e)) - Ks
e = mpf("1e-6")
assert abs((2 - 2*(2 - (2 - log(4)/log(lam)))) - mpf("-3.354")) < mpf("0.002")
assert u(e) < 0 and u(-e) < 0 and abs(log(u(2*e)/u(e), 2) - 2) < mpf("1e-4")

# CFP countermodel: b = 3 with three chains
R3 = lambda x: 3*atanh(tanh(x)**3)
K3 = findroot(lambda x: R3(x) - x, mpf("1.1"))
assert K3 > mpf("0.3") and abs(R3(K3) - K3) < mpf("1e-30")
y2, y3 = log(lam)/log(2), log(diff(R3, K3))/log(3)
assert y3 > 0 and y2 - y3 > mpf("0.008")
assert abs(log(4)/log(2) - log(9)/log(3)) < mpf("1e-35")

# exact linear flows: CFP, TSV, ONR
R_ = sp.Rational
x = sp.Symbol("x", positive=True)
D_, e1, e2 = 2, R_(3, 4), R_(3, 2)
for y in (e1, e2):
    k = D_/sp.Integer(1)/y
    assert sp.simplify((2**y*x)**k/2**D_ - x**k) == 0
assert D_/e1 != D_/e2                                                   # CFP
e3 = R_(7, 5)                                                            # TSV values
for power in (D_/e1, D_/e2, D_/e3, 3*D_/e3):
    assert not (power.is_integer and power % 2 == 0)                     # |u|^power is singular
assert (3*D_/R_(3, 2)) % 2 == 0                                          # control: y = 3/2 fails
assert 3*(D_/e3) != D_/e3                                                # TSV
assert min(D_/e1, D_/e2) == D_/e2 != D_/e1       # ONR
# NDI: exact recursion at D = 5 with m -> b^(3/2) m
t_, v_, w_, m_, b_ = sp.symbols("t v w m b", positive=True)
poly = lambda tt, vv, ww, mm: tt*mm**2 + vv*mm**4 + ww*mm**6
assert sp.simplify(b_**-5*poly(b_**2*t_, v_/b_, w_/b_**4, b_**R_(3, 2)*m_) - poly(t_, v_, w_, m_)) == 0
s_ = sp.Symbol("s", positive=True)
assert sp.simplify(sp.diff(poly(-s_, 0, 1, m_), m_).subs(m_, (s_/3)**R_(1, 4))) == 0   # beta = 1/4
ms = sp.sqrt((-1 + sp.sqrt(1 + 3*s_))/3)                                             # v = w = 1
assert sp.simplify(sp.diff(poly(-s_, 1, 1, m_), m_).subs(m_, ms)) == 0
assert sp.limit(ms**2/s_, s_, 0) == R_(1, 2)                                         # beta = 1/2

# S3: u_h = h + t moves h = 0 off the symmetric line: m ~ t^(1/3)
q_, z_ = sp.symbols("q z", positive=True)
assert sp.expand((2*q_**3*(q_*z_) + 4*(q_*z_)**3 - q_**3)/q_**3).subs(q_, 0) == 4*z_**3 - 1

# NDI without the sextic term
t, uu, m = sp.symbols("t u m")
m2 = -t/(2*uu)
assert sp.simplify(t*m2 + uu*m2**2 + t**2/(4*uu)) == 0
assert sp.Rational(5, 2) != 2
# control: a transverse decoration keeps the exponent
KY = lambda b: log(cosh(2*b))
bc = findroot(lambda b: KY(b) - Ks, mpf("0.6"))
assert abs(diff(KY, bc)) > mpf("0.5")
print("ok F04 lambda", mp.nstr(lam, 8), "y2", mp.nstr(y2, 6), "y3", mp.nstr(y3, 6))

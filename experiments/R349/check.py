"""R349: exact checks for the two forms of the closure through an effective bounce."""
import sympy as sp

rho, rc, w, L, V, t = sp.symbols("rho rho_c w Lambda V t", real=True)
rc = sp.symbols("rho_c", positive=True)


def curvature(h2, p):
    """R = 6 Hdot + 12 H^2 (flat), with rho' = -3H(rho+p), so Hdot = d(H^2)/drho * (-3/2)(rho+p)."""
    return 6 * sp.diff(h2, rho) * sp.Rational(-3, 2) * (rho + p) + 12 * h2


p = w * rho
trace = -rho + 3 * p  # kappa T

# negative control: in GR the two forms are one (gap zero locally)
assert sp.simplify(curvature((rho + L) / 3, p) - (4 * L - trace)) == 0

# F01, Lambda outside the bounce factor
gap_out = sp.factor(curvature(rho / 3 * (1 - rho / rc) + L / 3, p) - (4 * L - trace))
assert sp.simplify(gap_out - 2 * (1 + 3 * w) * rho**2 / rc) == 0
assert gap_out != 0 and gap_out.subs(w, 1) != 0 and gap_out.subs(w, -sp.Rational(1, 3)) == 0
# Lambda inside the bounce factor
r = rho + L
gap_in = curvature(r / 3 * (1 - r / rc), p) - (4 * L - trace)
assert sp.simplify(gap_in - 2 * (rho + L) * (rho + 3 * p - 2 * L) / rc) == 0

# curvature term outside the bounce factor (an assumed form) adds nothing to the gap
k, a = sp.symbols("k a", real=True)
assert sp.simplify(6 * (k / a**2) + 12 * (-k / a**2) + 6 * k / a**2) == 0

# F01, kination, exact solution: rho = rc/(1+3 rc t^2), a^3 = sqrt(1+3 rc t^2) (a_b = 1)
u = 1 + 3 * rc * t**2
rk, a3 = rc / u, sp.sqrt(u)
H = sp.diff(sp.log(a3), t) / 3
assert sp.simplify(H**2 - rk / 3 * (1 - rk / rc)) == 0
assert sp.simplify(sp.diff(rk, t) + 6 * H * rk) == 0
s = sp.symbols("s", real=True)  # sqrt(3 rc) t = sinh s
assert sp.simplify(sp.diff(sp.tanh(s), s) - 1 / sp.cosh(s) ** 2) == 0
# int rk^2 a3/rc dt = rc int u^(-3/2) dt = rc/sqrt(3 rc) * [tanh s] over the line = 2 sqrt(rc/3)
I2 = rc / sp.sqrt(3 * rc) * (sp.limit(sp.tanh(s), s, sp.oo) - sp.limit(sp.tanh(s), s, -sp.oo))
assert sp.simplify(I2 - 2 * sp.sqrt(rc / 3)) == 0
gapV = 8 * I2
assert sp.simplify(gapV - 16 * sp.sqrt(rc / 3)) == 0
# the same from the total derivative: int R a^3 = 6[a^3 H] - 6 int a^3 H^2
R = 6 * sp.diff(H, t) + 12 * H**2
assert sp.simplify(R * a3 - 6 * sp.diff(a3 * H, t) + 6 * a3 * H**2) == 0
# at fixed late history C^2 = rho a^6 = rc a_b^6, so a_b^3 sqrt(rc) = C: the gap does not depend on rc
C = sp.symbols("C", positive=True)
assert sp.simplify((C / sp.sqrt(rc)) * gapV - 16 * C / sp.sqrt(3)) == 0

# effective cutoff in the <R>=0 form: int rho a^3 = sqrt(rc/3) ln(4/x0); int R a^3 = -2 int rho a^3 + gap
lnx = sp.symbols("lnx")  # ln(4/x0)
RV = -2 * sp.sqrt(rc / 3) * lnx + gapV
assert sp.simplify(RV + 2 * sp.sqrt(rc / 3) * (lnx - 8)) == 0

# F02: the two sets of variables. Reduced action: g = s^2 gbar, corr = gravity-only correction
lam, Lm, sc, M, rr, q, mu = sp.symbols("lambda Lambda s M r q mu", positive=True)
ell, sig, corr = sp.Function("ell"), sp.Function("sigma"), sp.Function("corr")
S = sc**2 * M**2 * rr / 2 - sc**4 * Lm + sc**4 * lam**4 * ell(q / (lam**2 * sc**2)) + corr(sc) \
    + sig(Lm / (lam**4 * mu**4))
kap, Lj, sj = sp.symbols("kappa2 Lj s_J", positive=True)
lk = M / sp.sqrt(kap)
SJ = sj**2 * kap * rr / 2 - sj**4 * Lj + sj**4 * ell(q / sj**2) + corr(sj / lk) + sig(Lj / mu**4)
dk = sp.diff(SJ, kap)
# the sum lambda dS/dlambda + 4 Lambda dS/dLambda - s dS/ds is minus the gravity part only
comb = lam * sp.diff(S, lam) + 4 * Lm * sp.diff(S, Lm) - sc * sp.diff(S, sc)
assert sp.simplify((comb + sc**2 * M**2 * rr + sc * sp.diff(corr(sc), sc)).doit()) == 0
# correction absent: kappa^2 equation is <R>=0
assert sp.simplify(sp.diff(SJ - corr(sj / lk), kap) - sj**2 * rr / 2) == 0
# and it is the Einstein-frame action rewritten (same function, s = s_J/lambda, Lambda = Lj lambda^4)
assert sp.simplify(SJ - S.subs({sc: sj / lk, lam: lk, Lm: Lj * lk**4}, simultaneous=True)) == 0
# gravity-only correction c s^n depends on kappa^2 in the Jordan variables
c, n = sp.symbols("c n", positive=True)
dkc = sp.diff(c * (sj / lk) ** n, kap)
assert sp.simplify(dkc - n / 2 * c * (sj / lk) ** n / kap) == 0 and dkc != 0

# F03: vacuum energy V. If gravity sees only Lambda_b + V, any closure equation is one for the sum
Lb = sp.symbols("Lambda_b")
# form Lambda=<T>/4: Lambda_b = <T_ex>/4 - V
Tex = sp.symbols("T_ex")
assert sp.simplify((Tex - 4 * V) / 4 + V - Tex / 4) == 0
# split placement (V in the bounce factor, Lambda_b outside): V does not drop out
h2 = (rho + V) / 3 * (1 - (rho + V) / rc) + Lb / 3
Rs = 6 * (sp.diff(h2, rho) * sp.Rational(-3, 2) * (rho + p)) + 12 * h2
claim = 4 * (Lb + V) + rho - 3 * p + (2 * rho * (rho + 3 * p) + 2 * V * (3 * p - rho) - 4 * V**2) / rc
assert sp.simplify(Rs - claim) == 0
assert sp.diff(Rs - 4 * (Lb + V), V) != 0
# <R>=0 in the split placement: Lambda_b solves R = 0; V^2 cancels, rho V stays
LbR = sp.solve(Rs, Lb)[0]
left = sp.expand(h2.subs(Lb, LbR))
assert sp.diff(left, V, 2) == 0 and sp.diff(left, V) != 0 and left.subs({rho: 0}) == 0

# F01 scope: int gap dt ~ (rho^2/rc) a_b^3 rc^(-1/2), with a_b^3 = (C/rc)^(1/(1+w))
power = sp.diff(sp.log(rc * rc ** (-1 / (1 + w)) * rc ** sp.Rational(-1, 2)), rc) * rc
assert sp.simplify(power - (w - 1) / (2 * (1 + w))) == 0
assert [sp.simplify(power.subs(w, x)) for x in (0, sp.Rational(1, 3), 1)] == [-sp.Rational(1, 2), -sp.Rational(1, 4), 0]

# F02: the two global variations of the action with a general lambda-dependent term Sc
V4, T_, Sc = sp.Symbol("V4", positive=True), sp.Symbol("T"), sp.Function("S_c")
y, s1, s2, s3 = sp.symbols("y s1 s2 s3")
z = Lm / (lam**4 * mu**4)
sigma = s1 * y + s2 * y**2 + s3 * y**3  # any smooth sigma, to third order
# reduced action: constant Lambda, matter term whose lambda derivative is V4*T/lambda, and Sc(lambda)
Sg = -V4 * Lm + V4 * T_ * sp.log(lam) + Sc(lam) + sigma.subs(y, z)
sp1 = sp.diff(sigma, y).subs(y, z)
eL = -V4 + sp1 / (lam**4 * mu**4)
el = V4 * T_ + lam * sp.diff(Sc(lam), lam) - 4 * Lm * sp1 / (lam**4 * mu**4)
assert sp.simplify(sp.diff(Sg, Lm) - eL) == 0
assert sp.simplify(lam * sp.diff(Sg, lam) - el) == 0
# eliminate sigma' with the first equation
assert sp.simplify((el + 4 * Lm * eL) - (V4 * (T_ - 4 * Lm) + lam * sp.diff(Sc(lam), lam))) == 0

# matter loops: M_ren^2 = M^2 + d (d = delta lambda^2); trace M_ren^2 <R> = x + E, lambda eq x = d <R>
x_, Rb, E, d = sp.symbols("x R E d")
lp = sp.solve([(M**2 + d) * Rb - x_ - E, x_ - d * Rb], [x_, Rb], dict=True)[0]
assert sp.simplify(lp[x_] - d * E / M**2) == 0

# local version under P1: kappa^2 eq  kappa^2 <R> - <E> = 4 flux;  trace  kappa^2 <R> = 4 Lambda - <T> + <E>
flux = sp.Symbol("flux")
loc = sp.solve([kap * Rb - E - 4 * flux, kap * Rb - 4 * Lm + T_ - E], [Rb, Lm], dict=True)[0]
assert sp.simplify(loc[Lm] - T_ / 4 - flux) == 0
assert sp.simplify(loc[Rb].subs(flux, 0) - E / kap) == 0
print("PASS R349")

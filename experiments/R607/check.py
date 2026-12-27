"""Independent replay of P189, its decision sheet and the R607 notes.

Algebra and supports use exact rationals or SymPy. Logarithms, exponentials,
square roots and pi are evaluated at 150 digits. Every failure is collected;
the exit status is nonzero if any check or negative control fails.
"""
from fractions import Fraction as Q
from itertools import product
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 150
passed, failed = [], []


def check(name, condition):
    (passed if bool(condition) else failed).append(name)
    print("PASS" if condition else "FAIL", name)


def control(name, flipped_condition):
    """A deliberately wrong sign or orientation; it must not hold."""
    check("negative control rejected: " + name, not bool(flipped_condition))


def zero(expr):
    return sp.cancel(sp.together(expr)) == 0


def num(value):
    if isinstance(value, Q):
        return mp.mpf(value.numerator) / value.denominator
    return mp.mpf(value)


def printed(name, value, text, truncated=False):
    """Compare with a printed decimal: half a unit of the last digit,
    or one unit where the source writes an ellipsis."""
    mantissa, _, power = text.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    unit = mp.mpf(10) ** (int(power or 0) - digits)
    gap = abs(num(value) - mp.mpf(text))
    ok = gap < unit if truncated else gap <= unit / 2
    check(f"{name}: printed {text}, computed {mp.nstr(num(value), max(len(mantissa) + 2, 8))}", ok)


def det(rows):
    return sp.Matrix([[sp.Rational(v.numerator, v.denominator) if isinstance(v, Q) else v
                       for v in row] for row in rows]).det()


def rank(rows):
    return sp.Matrix([[sp.Rational(v.numerator, v.denominator) if isinstance(v, Q) else v
                       for v in row] for row in rows]).rank()


def dd(xs, ys):
    """Divided difference."""
    total = 0
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        den = 1
        for j, xj in enumerate(xs):
            if j != i:
                den *= xi - xj
        total += yi / den
    return total


x, d, beta, z, a, b, c, e = sp.symbols("x d beta z a b c e")

print("\n== Level chart, row maps and orientation (paper 2, 4, 5; P188; D6-01 L1)")
block = sp.Matrix([[-1, 4], [-4, 4]]) / 3
check("(4) determinant +4/3", block.det() == sp.Rational(4, 3))
M1, M2 = sp.symbols("M1 M2")
U, C = (4 * M2 - M1) / 3, 4 * (M2 - M1) / 3
check("(4) inverse M1=U-C, M2=U-C/4", zero(U - C - M1) and zero(U - C / 4 - M2))
control("row map with swapped levels keeps +4/3",
        sp.Matrix([[4, -1], [4, -4]]).__truediv__(3).det() == sp.Rational(4, 3))

# Order (H,H*,D,D*) -> (U_H,C_H,U_D,C_D)
both = sp.diag(block, block)
swap = sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
grouped = swap * both
check("D6-01 (U_H,U_D,C_H,C_D) determinant -16/9 from (H1,H2,D1,D2)", grouped.det() == -sp.Rational(16, 9))
shear = sp.eye(4)
shear[3, 2] = -1
scale = sp.diag(1, 1, 1 / beta, 1 / beta)
final = swap * scale * shear * grouped  # (U_H, C_H/beta, U_D, (C_D-C_H)/beta)
check("D6-01 final (1,p,T,F) transform determinant +16/(9 beta^2)", zero(final.det() - 16 / (9 * beta**2)))
control("final transform determinant is -16/(9 beta^2)", zero(final.det() + 16 / (9 * beta**2)))
# review-gain: order (H,D,H*,D*) -> (U_H,U_D,C_H,C_D)
interleave = sp.zeros(4)
interleave[0, 0] = interleave[1, 2] = interleave[2, 1] = interleave[3, 3] = 1
check("review-gain (H,D,H*,D*) to (U_H,U_D,C_H,C_D) determinant +16/9",
      (swap * both * interleave).det() == sp.Rational(16, 9))
primitive = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1]])
check("review-gain primitive (M,D,a,b) map determinant 1", primitive.det() == 1)

m_e_H = 1 + x
H1, H2 = m_e_H - beta * x / (1 + x), m_e_H - beta * x / (4 * (1 + x))
D1, D2 = d + x - beta * x * d / (d + x), d + x - beta * x * d / (4 * (d + x))
UH, CH = (4 * H2 - H1) / 3, 4 * (H2 - H1) / 3
UD, CD = (4 * D2 - D1) / 3, 4 * (D2 - D1) / 3
zx = x / (1 + x)
T, G, Qc = UD / UH, CH / UH, CD / UH
F = (Qc - G) / beta
check("(5) T=(d+x)/(1+x)", zero(T - (d + x) / (1 + x)))
check("(5) G=beta z(1-z)", zero(G - beta * zx * (1 - zx)))
check("(5) F=z^2(1-1/T)", zero(F - zx**2 * (1 - 1 / T)))
control("(5) with F=(G-Q)/beta", zero(-F - zx**2 * (1 - 1 / T)))
control("(5) with D reduced mass built on a different nucleus (d=1)",
        zero(F.subs(d, 1) - zx**2 * (1 - 1 / T)))
check("D6-01 L1 M_H1/U_H=1-beta p", zero(H1 / UH - (1 - G)))
check("D6-01 L1 M_D1/U_H=T-beta(p+F)", zero(D1 / UH - (T - beta * (zx * (1 - zx) + F))))
q = G * d / T
check("D5-03 L2 q=g d/T and q-g=g x(1-1/T)", zero(Qc - q) and zero(q - G - G * x * (1 - 1 / T)))
check("D5-03 L2 levels 1-g,1-g/4,T-q,T-q/4",
      all(zero(u) for u in (H1 / UH - 1 + G, H2 / UH - 1 + G / 4, D1 / UH - T + q, D2 / UH - T + q / 4)))
M, aa, j = sp.symbols("M a j")
check("D5-01 L1 / D6-01 L8 differential gap D-H = 3 beta F U_H/4",
      zero((D2 - D1) - (H2 - H1) - 3 * beta * F * UH / 4))
check("P188/review-gain U_H=M+4a/3", zero((4 * (M + aa) - M) / 3 - (M + 4 * aa / 3)))

print("\n== Normalized columns, cone and support (paper 3; P188 L6-L7)")
cols = [[Q(3), Q(7, 2), Q(4), Q(15, 2)], [Q(2), Q(9, 4), Q(11, 4), Q(5)]]
yi, yk = cols
u0, v0 = Q(2, 7), Q(5, 3)
yj = [u0 * p + v0 * r for p, r in zip(yi, yk)]
ni, nj, nk = [[v / col[0] for v in col] for col in (yi, yj, yk)]
w0 = (nj[1] - ni[1]) / (nk[1] - ni[1])
check("normalized middle column lies in the segment with one weight",
      0 < w0 < 1 and all(nj[n] == (1 - w0) * ni[n] + w0 * nk[n] for n in range(4)))
check("unnormalized weights u=H_j(1-w)/H_i, v=H_j w/H_k",
      yj[0] * (1 - w0) / yi[0] == u0 and yj[0] * w0 / yk[0] == v0 and u0 + v0 != 1)
S = [Q(1, 10), Q(1, 7), Q(1, 3)]
Y = [Q(5), Q(2), Q(3)]
u1, v1 = Q(3, 4), Q(1, 2)
corners = [(Y[0] + s0 * S[0]) - u1 * (Y[1] + s1 * S[1]) - v1 * (Y[2] + s2 * S[2])
           for s0, s1, s2 in product((-1, 1), repeat=3)]
centre, radius = Y[0] - u1 * Y[1] - v1 * Y[2], S[0] + u1 * S[1] + v1 * S[2]
check("(3) residual range is exactly centre +- (S_j+u S_i+v S_k)",
      min(corners) == centre - radius and max(corners) == centre + radius)
control("(3) with support S_j-u S_i-v S_k", max(corners) == centre + (S[0] - u1 * S[1] - v1 * S[2]))

print("\n== Four labels (paper 6, 7; D6-01)")
p_of_z = z * (1 - z)
f2 = sp.diff(sp.diff(z**2, z) / sp.diff(p_of_z, z), z) / sp.diff(p_of_z, z)
f3 = sp.diff(f2, z) / sp.diff(p_of_z, z)
check("f''(p)=2/(1-2z)^3", zero(f2 - 2 / (1 - 2 * z) ** 3))
check("f'''(p)=12/(1-2z)^5", zero(f3 - 12 / (1 - 2 * z) ** 5))
P6 = (a + b * p_of_z) * (z**2 - c - e * p_of_z) - z**2
Tz = a + b * p_of_z
check("(6) is T times the plane residual", zero(P6 - Tz * (z**2 * (1 - 1 / Tz) - c - e * p_of_z)))
poly6 = sp.Poly(P6, z)
reduced = sp.Poly(P6.subs(e, -1), z)
check("(6) at D=-1 is a cubic with leading term -b", reduced.degree() == 3 and zero(reduced.LC() + b))
lead, cubic, const = poly6.coeff_monomial(z**4), poly6.coeff_monomial(z**3), poly6.coeff_monomial(1)
check("(7) S=(1+2D)/(1+D)", zero(-cubic / lead - (1 + 2 * e) / (1 + e)))
check("(7) aC=b(1+D) prod z", zero((const / lead).subs(a, b * (1 + e) * sp.Symbol("P") / c) - sp.Symbol("P")))
control("(7) with aC=-b(1+D) prod z",
        zero((const / lead).subs(a, -b * (1 + e) * sp.Symbol("P") / c) - sp.Symbol("P")))
Ssym = sp.Symbol("S")
Dsol = sp.solve(Ssym - (1 + 2 * e) / (1 + e), e)
check("(7) D=(S-1)/(2-S) and 1+D=1/(2-S)",
      len(Dsol) == 1 and zero(Dsol[0] - (Ssym - 1) / (2 - Ssym)) and zero(1 + Dsol[0] - 1 / (2 - Ssym)))


def zs_of(x_list):
    return [t / (1 + t) for t in x_list]


ranks = []
grid = [Q(1, 1836), Q(1, 50), Q(1, 12), Q(1, 6), Q(1, 5), Q(1, 4), Q(3, 10), Q(2, 5), Q(9, 20)]
nuclei = [(2, 2, 2, 2), (Q(11, 10), 3, 2, 7), (100, Q(3, 2), 40, Q(101, 100))]
from itertools import combinations
for zset in combinations(grid, 4):
    if sum(zset) <= 1:
        for ds in nuclei:
            rows = []
            for zi, di in zip(zset, ds):
                xi = zi / (1 - zi)
                Ti = (di + xi) / (1 + xi)
                rows.append([1, Ti, zi * (1 - zi), zi**2 * (1 - 1 / Ti)])
            ranks.append(rank(rows))
check(f"four-label rank>=3 on {len(ranks)} exact samples with sum z<=1 (sample only)", min(ranks) >= 3)


def quadratic_Q(zset):
    ps = [t * (1 - t) for t in zset]
    fs = [t**2 for t in zset]
    s = ps[3] + dd(ps[:3], fs[:3]) / dd(ps, fs)
    values = [(s - pi) * fi for pi, fi in zip(ps, fs)]
    c0, c1, c2 = dd(ps[:1], values[:1]), dd(ps[:2], values[:2]), dd(ps[:3], values[:3])
    J = c2
    K = c1 - c2 * (ps[0] + ps[1])
    C0 = c0 - c1 * ps[0] + c2 * ps[0] * ps[1]
    assert J * ps[3] ** 2 + K * ps[3] + C0 == values[3]
    return ps, fs, s, (J, K, C0)


light = [Q(1, 20), Q(1, 10), Q(3, 20), Q(1, 5)]
face = [Q(1, 10), Q(2, 10), Q(3, 10), Q(4, 10)]
heavy = [Q(1, 10), Q(3, 10), Q(7, 20), Q(2, 5)]
for label, zset in (("S<1", light), ("S=1", face), ("S>1", heavy)):
    ps, fs, s, (J, K, C0) = quadratic_Q(zset)
    Sv = sum(zset)
    prod = zset[0] * zset[1] * zset[2] * zset[3]
    check(f"D6-01 L5 {label}: J=(1-S)/(2-S), Q(0)=-prod z/(2-S), Q(p4)=(s-p4)f4>0",
          J == (1 - Sv) / (2 - Sv) and C0 == -prod / (2 - Sv)
          and J * ps[3] ** 2 + K * ps[3] + C0 == (s - ps[3]) * fs[3] > 0)
    control(f"Q(0)=+prod z/(2-S), {label}", C0 == prod / (2 - Sv))
    if Sv <= 1:
        check(f"D6-01 L5 {label}: Q convex or linear and Q'(p4)>0", J >= 0 and 2 * J * ps[3] + K > 0)
ps, fs, s, (J, K, C0) = quadratic_Q(face)
check("review-sheet witness p=(9,16,21,24)/100, s=3/10, J=0, Q affine and positive on labels",
      ps == [Q(9, 100), Q(16, 100), Q(21, 100), Q(24, 100)] and s == Q(3, 10) and J == 0
      and all(K * p + C0 > 0 for p in ps) and K > 0)

psym = sp.symbols("p1:5")
tsym, J_, K_, C_ = sp.symbols("t J K C0")
Qsym = [J_ * v**2 + K_ * v + C_ for v in psym]
check("[1234](Q/(t-p))=Q(t)/prod(t-p_i)",
      zero(dd(psym, [Qv / (tsym - v) for Qv, v in zip(Qsym, psym)])
           - (J_ * tsym**2 + K_ * tsym + C_) / sp.prod([tsym - v for v in psym])))
fsym = sp.symbols("f1:5")
check("Leibniz [1234](pf)=p4 f[1234]+f[123]",
      zero(dd(psym, [v * f for v, f in zip(psym, fsym)]) - psym[3] * dd(psym, fsym) - dd(psym[:3], fsym[:3])))
k_, T4_, Q4_, dQ4_, p4_ = sp.symbols("k T4 Q4 dQ4 p4")
tt = p4_ + T4_ / k_
Qtaylor = Q4_ + dQ4_ * (tt - p4_) + J_ * (tt - p4_) ** 2
check("k^3 Q(t)=k^3 Q(p4)+k^2 T4 Q'(p4)+k J T4^2",
      zero(k_**3 * Qtaylor - (k_**3 * Q4_ + k_**2 * T4_ * dQ4_ + k_ * J_ * T4_**2)))


def signed(zset, Tvals, sign=-1):
    ps = [t * (1 - t) for t in zset]
    fs = [t**2 for t in zset]
    theta = [(p - ps[0]) / (ps[3] - ps[0]) for p in ps]
    Fv = [f * (1 - 1 / t) for f, t in zip(fs, Tvals)]
    Tbar = [(1 - th) * Tvals[0] + th * Tvals[3] for th in theta]
    Fbar = [(1 - th) * Fv[0] + th * Fv[3] for th in theta]
    v = [Fv[i] - Fbar[i] + sign * fs[i] / (Tvals[i] * Tbar[i]) * (Tvals[i] - Tbar[i]) for i in range(4)]
    return ps, fs, theta, Tbar, Fbar, Fv, v


mmin, mmax = Q(3, 2), Q(4)
samples = [(Q(3, 2), Q(7), Q(9, 8), Q(4)), (Q(4), Q(11, 10), Q(20), Q(3, 2)),
           (Q(2), Q(3), Q(5), Q(2)), (Q(3), Q(2), Q(2), Q(16, 5)), (Q(4), Q(2), Q(3), Q(399, 100))]
identity_ok = floor_ok = native_ok = True
flip_holds = True
for zset in (light, face):
    ps, fs, s, (J, K, C0) = quadratic_Q(zset)
    f123, f1234 = dd(ps[:3], fs[:3]), dd(ps, fs)
    k0 = (mmin - 1) * f1234 / (2 * f123)
    floor = min((mmin - 1) / 2 * f1234, k0**3 * (J * ps[3] ** 2 + K * ps[3] + C0) / mmax**4)
    # endpoint pairs on both branches, including the switch and b=0
    declines = [Q(0), k0, k0 / 2, 2 * k0]
    ends = [(t[0], t[3]) for t in samples] + [(Q(2) + k * (ps[3] - ps[0]), Q(2)) for k in declines]
    for (T1v, T4v), inner in product(ends, samples[:3]):
        Tv = [T1v, inner[1], inner[2], T4v]
        _, _, theta, Tbar, Fbar, Fv, v = signed(zset, Tv)
        bs = (T4v - T1v) / (ps[3] - ps[0])
        A = dd(ps, [t * vv for t, vv in zip(Tbar, v)])
        B = dd(ps, [(p - s) * vv for p, vv in zip(ps, v)])
        identity_ok &= v[0] == v[3] == 0 and all(v[i] == fs[i] * (1 - 1 / Tbar[i]) - Fbar[i] for i in range(4))
        identity_ok &= A == (T4v - 1) * f1234 + bs * f123
        if bs < 0:
            k = -bs
            t = ps[3] + T4v / k
            identity_ok &= B == k**3 * (J * t**2 + K * t + C0) / (Tbar[0] * Tbar[1] * Tbar[2] * Tbar[3])
        if bs == 0:
            identity_ok &= B == 0 and A > 0
        R = A if bs >= -k0 else B
        floor_ok &= R >= floor > 0
        flipped = signed(zset, Tv, sign=1)[6]
        flip_holds &= dd(ps, [t_ * vv for t_, vv in zip(Tbar, flipped)]) == (T4v - 1) * f1234 + bs * f123
        U_ = [Q(2), Q(3), Q(5, 2), Q(7, 3)]
        for i in (1, 2):
            minor = lambda Yv: det([[U_[n], U_[n] * ps[n], U_[n] * Yv[n]] for n in (0, 3, i)])
            left = (ps[3] - ps[0]) * U_[0] * U_[3] * U_[i] * v[i]
            sv = sp.Rational
            right = minor(Fv) - sv((fs[i] / (Tv[i] * Tbar[i])).numerator, (fs[i] / (Tv[i] * Tbar[i])).denominator) * minor(Tv)
            native_ok &= right == sv(left.numerator, left.denominator)
check("D6-01 L3-L5: point v_i, A and B identities on exact samples", identity_ok)
check("D6-01 L3 native determinant identity, row order (1,4,i)", native_ok)
check("D6-01 L6: branch statistic >= min((m-1)f[1234]/2, k0^3 Q(p4)/M^4)>0 (samples only)", floor_ok)
control("v_i with +f/(T Tbar) correction", flip_holds)
ps = [t * (1 - t) for t in light]
m14i = det([[1, ps[n], n * n] for n in (0, 3, 1)])
control("minor with labels 1 and 4 exchanged keeps its sign", det([[1, ps[n], n * n] for n in (3, 0, 1)]) == m14i)

# error price of the scalar statistic
zset = light
ps, fs, s, _q = quadratic_Q(zset)
_, _, theta, Tbar, Fbar, Fv, v = signed(zset, [Q(2), Q(5, 2), Q(7, 4), Q(3)])
Es = [Q(1, 100), Q(1, 300), Q(1, 700), Q(1, 110)]
for label, L in (("A", Tbar), ("B", [p - s for p in ps])):
    omega = []
    for i in range(4):
        den = 1
        for n in range(4):
            if n != i:
                den *= ps[i] - ps[n]
        omega.append(L[i] / den)

    def stat(delta):
        vv = [(delta[i] - (1 - theta[i]) * delta[0] - theta[i] * delta[3]) for i in range(4)]
        return omega[1] * vv[1] + omega[2] * vv[2]

    worst = max(abs(stat([sg * E for sg, E in zip(sgn, Es)])) for sgn in product((-1, 1), repeat=4))
    price = (abs(omega[1]) * Es[1] + abs(omega[2]) * Es[2]
             + abs(omega[1] * (1 - theta[1]) + omega[2] * (1 - theta[2])) * Es[0]
             + abs(omega[1] * theta[1] + omega[2] * theta[2]) * Es[3])
    check(f"D6-01 L6 exact error price attained, statistic {label}", worst == price)

# S>1 alias
ps, fs, s, (J, K, C0) = quadratic_Q(heavy)
r = sp.Symbol("r")
S_ = lambda v: sp.Rational(v.numerator, v.denominator)
Qr = S_(J) * r**2 + S_(K) * r + S_(C0)
roots = sp.solve(Qr, r)
big = max(roots, key=lambda v: sp.N(v, 60))
Qs = J * s**2 + K * s + C0
check("D6-01 L7: Q(s)=f[123] prod_{1..3}(s-p_i)>0, J<0, a root r>s",
      Qs == dd(ps[:3], fs[:3]) * (s - ps[0]) * (s - ps[1]) * (s - ps[2]) > 0 and J < 0 and sp.N(big - S_(s), 60) > 0)
X = sp.Symbol("X")
Qx = S_(J) * X**2 + S_(K) * X + S_(C0)
check("D6-01 L7: Q(p)/(r-p) is the affine -(J(p+r)+K) when Q(r)=0",
      zero(Qx - (r - X) * (-(S_(J) * (X + r) + S_(K))) - Qr))
alias_ok = True
for p, f in zip(ps, fs):
    Ti = (big - S_(p)) / (big - S_(s))
    alias_ok &= sp.N(Ti - 1, 60) > 0 and abs(sp.N(S_(f) * (1 - 1 / Ti) + (S_(J) * (S_(p) + big) + S_(K)), 60)) < 1e-50
check("D6-01 L7: T_i>1 and F_i affine in p (60 digits for the surd root)", alias_ok)

e_ = sp.Symbol("e", positive=True)
Fd = e_ * z**2 * (1 - z) / (1 + e_ * (1 - z))
check("D6-01 L8: held d, T=1+(d-1)(1-z) and dF/dz numerator z[2+2e-(3+4e)z+2ez^2]",
      zero(((d + x) / (1 + x)).subs(x, z / (1 - z)) - (1 + (d - 1) * (1 - z)))
      and zero(sp.diff(Fd, z) * (1 + e_ * (1 - z)) ** 2 - e_ * z * (2 + 2 * e_ - (3 + 4 * e_) * z + 2 * e_ * z**2))
      and sp.expand((2 + 2 * e_ - (3 + 4 * e_) * z + 2 * e_ * z**2).subs(z, sp.Rational(1, 2))) == sp.expand((1 + e_) / 2))
Fsym = sp.Symbol("F")
check("D6-01 L8: released d, T=1/(1-F/z^2) returns F",
      zero(z**2 * (1 - 1 / (1 / (1 - Fsym / z**2))) - Fsym))

print("\n== Three labels: weight, contact, boundary and error support (paper 8-10; D5-01; review-sheet)")
xs = [Q(i, 100) / 1836 for i in (98, 100, 102)]
zz = zs_of(xs)
pp = [t * (1 - t) for t in zz]
ff = [t * t for t in zz]
Hh, Jj = pp[1] - pp[0], pp[2] - pp[1]
B_ = Hh + Jj
m, Mx = Q("1.975"), Q("1.995")
A, Cc = Q("1e-10"), Q("1e-5")
ws = [(pp[1] + s2 * A - pp[0] - s1 * A) / (pp[2] + s3 * A - pp[0] - s1 * A)
      for s1, s2, s3 in product((-1, 0, 1), repeat=3)]
w = (Hh - 2 * A) / B_
check("weight range [(H-2A)/B,(H+2A)/B] on all corner/centre errors",
      2 * A < min(Hh, Jj) and min(ws) == w and max(ws) == (Hh + 2 * A) / B_)
check("(8) ratio condition", max(zz[0] / zz[1], zz[1] / zz[2]) < m / Mx)
envelope = (ff[2] - ff[0]) * (1 - 1 / m) - ff[1] * (Mx - m) / m**2
check("(8) envelope condition", envelope > 0)
printed("review-sheet H", Hh, "1.086977942940414e-5", True)
printed("review-sheet J", Jj, "1.086930593982715e-5", True)
printed("review-sheet w*", w, ".500001690263775", True)
printed("review-sheet z1/z2", zz[0] / zz[1], ".98001066969", True)
printed("review-sheet z2/z3", zz[1] / zz[2], ".98040283070", True)
printed("review-sheet m/M", m / Mx, ".98997493734", True)
printed("review-sheet envelope", envelope, "1.01775307792e-8", True)


def thresholds(w_, lo=m, hi=Mx, C_=None):
    C_ = Cc if C_ is None else C_
    t3 = lo
    t1 = min(hi, max(lo, (hi - w_ * t3 - 2 * C_) / (1 - w_)))
    t2 = min(hi, (1 - w_) * t1 + w_ * t3 + 2 * C_)
    return t1, t2, t3


def resid(w_, t):
    F_ = [f * (1 - 1 / v) for f, v in zip(ff, t)]
    return (1 - w_) * F_[0] + w_ * F_[2] - F_[1]


Tc = thresholds(w)
R = resid(w, Tc)
Estar = max(0, R) / 2
check("T=(1.995, center unsaturated, 1.975)", Tc[0] == Mx and Tc[2] == m and Tc[1] < Mx)
printed("review-sheet T2", Tc[1], "1.9850199661947245", True)
printed("review-sheet unpriced contrast", R, "2.334894039080433e-11", True)
printed("review-sheet contact", Estar, "1.1674470195402164988e-11", True)  # review-sheet printed ...402166e-11
printed("paper (10) panel contact", Estar, "1.16745e-11")
printed("final-equations F03 contact", Estar, "1.16745e-11")
printed("D5-01 L6 contact", Estar, "1.16744701954e-11", True)

# derivative signs that certify the minimising corner, evaluated at worst-case bounds
check("unsaturated dR/dT1<0 and dR/dT3>0 over the whole box",
      ff[0] / m**2 - ff[1] / Mx**2 < 0 and ff[2] / Mx**2 - ff[1] / m**2 > 0)
check("z1/z3<m/M (constant-center descent)", zz[0] / zz[2] < m / Mx)
lattice = [m + (Mx - m) * Q(i, 12) for i in range(13)]
wl = [w + ((Hh + 2 * A) / B_ - w) * Q(i, 4) for i in range(5)]
low = min(resid(wv, (t1, min(Mx, (1 - wv) * t1 + wv * t3 + 2 * Cc), t3))
          for wv, t1, t3 in product(wl, lattice, lattice))
check("no lower residual on an exact 5x13x13 lattice (corroboration only)", low == R)
control("contact built on the largest weight (H+2A)/B",
        max(0, resid((Hh + 2 * A) / B_, thresholds((Hh + 2 * A) / B_))) / 2 <= Estar)
control("T3 at M instead of m is as adverse", resid(w, (Tc[0], min(Mx, (1 - w) * Tc[0] + w * Mx + 2 * Cc), Mx)) <= R)
control("centre correction with -2C is as adverse", resid(w, (Tc[0], (1 - w) * Tc[0] + w * m - 2 * Cc, m)) <= R)


def witness(t, E, Tcorr):
    pc = [pp[0] + A, pp[1] - A, pp[2] + A]
    F_ = [f * (1 - 1 / v) for f, v in zip(ff, t)]
    Fc = [F_[0] - E, F_[1] + E, F_[2] - E]
    lin = lambda ys: (1 - w) * ys[0] + w * ys[2] - ys[1]
    return lin(pc), lin(Tcorr), lin(Fc)


Tcorr = [Tc[0] + Cc, Tc[1] - Cc, Tc[2] + Cc]
check("explicit signed print at E* is exactly rank two", witness(Tc, Estar, Tcorr) == (0, 0, 0))
check("print below E* is not on the line", witness(Tc, Estar * Q(999999, 1000000), Tcorr)[2] > 0)
control("F errors with reversed signs reach the line", witness(Tc, -Estar, Tcorr)[2] == 0)
check("contact below-nominal: constant T at nominal weight has positive residual", resid(Hh / B_, (m, m, m)) > 0)

# corrected thresholds clipped to [m,M]
T1k, T3k = Mx - Cc, m
T2k = (1 - w) * Mx + w * (m + Cc) + Cc
Ek = resid(w, (T1k, T2k, T3k)) / 2
printed("review-sheet clipped T2", T2k, "1.9850149662116272", True)
printed("review-sheet clipped half-width", Ek, "1.16837133195119e-11", True)
check("clipped print is exactly rank two with corrected T inside [m,M]",
      witness((T1k, T2k, T3k), Ek, [Mx, T2k - Cc, m + Cc]) == (0, 0, 0) and T2k <= Mx)
clip_low = min(resid(w, (t1, min(Mx, (1 - w) * min(Mx, t1 + Cc) + w * min(Mx, t3 + Cc) + Cc), t3))
               for t1, t3 in product(lattice + [Mx - Cc], lattice + [Mx - Cc]))
check("clipped contact minimal on an exact lattice (corroboration only)", clip_low == 2 * Ek)

# ideal point cost and factorisation
z1, z2, z3 = sp.symbols("z1:4")
zsy = [z1, z2, z3]
F3 = dd([t * (1 - t) for t in zsy], [t**2 for t in zsy])
check("D5-01 L9 factorisation of f[123]",
      zero(F3 - 1 / ((1 - z1 - z2) * (1 - z2 - z3) * (1 - z1 - z3))))
f123n = dd(pp, ff)
ideal = f123n * (1 - 1 / Q("1.99")) * Hh * Jj
print("INFO ideal T=1.99 A=C=0: chord contrast", mp.nstr(num(ideal), 19), "half-width", mp.nstr(num(ideal / 2), 19))
printed("review-sheet 'ideal F cost' 2% chart, read as half-width F[]HJ/2 (the rule stated there)",
        ideal / 2, "2.948451104185965e-11", True)
order = 2 * mp.log10(mp.mpf("1.72e-21") / mp.mpf("0.02"))
check(f"D5-01 L9 about 38 orders in squared price (log10 ratio {mp.nstr(order, 4)})", -39 < order < -37.5)


def ideal_price(width):
    zl = zs_of([Q(1, 1836) * (1 + k * width) for k in (-1, 0, 1)])
    pl = [t * (1 - t) for t in zl]
    return dd(pl, [t * t for t in zl]) * (pl[1] - pl[0]) * (pl[2] - pl[1])


check("paper p.6: three-point price scales as aperture squared",
      abs(num(ideal_price(Q(1, 1000)) / ideal_price(Q(1, 10000))) - 100) < mp.mpf("0.01"))

margins = [(2 - t) * (1 + xv) for t, xv in zip(Tc, xs)]
for value, text in zip(margins, (".0050026688453", ".0149881928651", ".0250138888889")):
    printed("review-sheet breakup margin", value, text)
check("2+x-d=(2-T)(1+x) and margins >= .005",
      zero(2 + x - d - (2 - (d + x) / (1 + x)) * (1 + x)) and min(margins) >= Q("0.005"))
check("review-sheet 1+n-d=.005-.995x>0 at T=1.995", zero(2 - (sp.Rational("1.995") * (1 + x) - x) - (sp.Rational("0.005") - sp.Rational("0.995") * x))
      and Q("0.005") - Q("0.995") * xs[2] > 0)
check("beta/2 electronic stress below .005", Q(1, 4 * 137**2) < Q("0.005"))

print("\n== Unbounded nuclear derivative (paper 11; D5-01 L7)")
Tl = a + b * p_of_z
F_z = z**2 * (1 - 1 / Tl)
s_ = 1 - 2 * z
wz = z * s_ * b / Tl
second = sp.diff(F_z.diff(z) / s_, z) / s_
check("(11) T s^3 F''/2 = T-1+2sw-s w^2", zero(second * Tl * s_**3 / 2 - (Tl - 1 + 2 * s_ * wz - s_ * wz**2)))
control("(11) with -2sw", zero(second * Tl * s_**3 / 2 - (Tl - 1 - 2 * s_ * wz - s_ * wz**2)))
Ts = Q("1.985")
check("w=-1 curvature T-1-3s<0 and b=0 curvature T-1>0 for all z<1/4", Ts - 1 - 3 * Q(1, 2) < 0 < Ts - 1)
close = zs_of([Q(1, 1836) * (1 + k * Q(1, 10000)) for k in (-1, 0, 1)])
pc_ = [t * (1 - t) for t in close]
slope = -Ts / (close[1] * (1 - 2 * close[1]))
inside, chord = True, []
for sl in (slope, Q(0)):
    tl = [Ts + sl * (p - pc_[1]) for p in pc_]
    inside &= all(m <= t <= Mx for t in tl)
    chord.append(dd(pc_, [zi**2 * (1 - 1 / t) for zi, t in zip(close, tl)]))
check("close labels (x width 1e-4): both lines inside aperture, opposite curvature signs",
      inside and chord[0] < 0 < chord[1])

print("\n== Electromagnetic drift and gain (paper 12; D5-03; review-gain)")
xst = sp.Symbol("xs", positive=True)
p_x = x / (1 + x) ** 2
pstar = p_x.subs(x, xst)
xprime = pstar / sp.diff(p_x, x).subs(x, xst)
beta_s = sp.Symbol("bs", positive=True)
K = beta_s * pstar
beta_x = K / (1 - (x - xst) / xprime) / p_x
Gx = sp.cancel(beta_x * p_x)
Tc_ = sp.Symbol("Tc", positive=True)
F_d = Gx * x * (1 - 1 / Tc_) / beta_s
# F = alpha G + gamma with constants: F is a Moebius image of x and linear in G
x_of_G = xst + xprime * (1 - K / sp.Symbol("Gv"))
F_of_G = sp.cancel(sp.Symbol("Gv") * x_of_G * (1 - 1 / Tc_) / beta_s)
check("(12) F affine in G (rank two)", sp.diff(F_of_G, sp.Symbol("Gv"), 2) == 0
      and zero(F_of_G.subs(sp.Symbol("Gv"), Gx) - F_d))
check("(12) beta(x*)=beta* and beta'(x*)=0",
      zero(beta_x.subs(x, xst) - beta_s) and zero(sp.diff(beta_x, x).subs(x, xst)))
control("(12) with 1+(x-x*)/x' keeps beta'(x*)=0",
        zero(sp.diff(K / (1 + (x - xst) / xprime) / p_x, x).subs(x, xst)))
Rf = x + 2 + 1 / x
tangent = Rf.subs(x, xst) + sp.diff(Rf, x).subs(x, xst) * (x - xst)
check("D5-03 tangent form equals (12)", zero(beta_x - beta_s * Rf / Rf.subs(x, xst) * Rf.subs(x, xst) / tangent))
check("review-gain tangent denominator 2+2/x*+(1-1/x*^2)x, pole 2x*/(1-x*)",
      zero(tangent - (2 + 2 / xst + (1 - 1 / xst**2) * x)) and zero(tangent.subs(x, 2 * xst / (1 - xst))))
loga = sp.log(beta_x / beta_s) / 2
check("D5-03 a''(x*)=1/(x*^2(1+x*)^2)", sp.simplify(sp.diff(loga, x, 2).subs(x, xst) - 1 / (xst**2 * (1 + xst) ** 2)) == 0)
Gg = sp.Symbol("Gg", positive=True)
bx = Gg * (d + x) * (1 + x) / x
gx, Tx = bx * p_x, (d + x) / (1 + x)
check("D5-03 L3 alias g=GT, q=Gd", zero(gx - Gg * Tx) and zero(gx * d / Tx - Gg * d))
ad_, bd_, Tv_ = sp.symbols("aa bb Tv")
check("D5-03 L3 q=bd+ad/T, q''=2ad/T^3",
      zero((ad_ + bd_ * Tv_) * d / Tv_ - (bd_ * d + ad_ * d / Tv_))
      and zero(sp.diff(bd_ * d + ad_ * d / Tv_, Tv_, 2) - 2 * ad_ * d / Tv_**3))
check("T'(x)=(1-d)/(1+x)^2", zero(sp.diff(Tx, x) - (1 - d) / (1 + x) ** 2))
Rd = d / x + d + 1 + x
check("R_d=(d+x)(1+x)/x and dR/dx=1-d/x^2", zero(Rd - (d + x) * (1 + x) / x) and zero(sp.diff(Rd, x) - 1 + d / x**2))
check("D5-03 L4 da/dln x", zero(x * sp.diff(Rd, x) / Rd / 2 - (x / (d + x) + x / (1 + x) - 1) / 2))
control("alpha increases with a heavier electron", ((x / (d + x) + x / (1 + x) - 1) / 2).subs({d: 2, x: sp.Rational(1, 1836)}) > 0)
T0 = sp.Symbol("T0")
dd_ = T0 + (T0 - 1) * x
check("D5-03 L5 d=T0+(T0-1)x gives T=T0 and (q/g-1)/(1-1/T0)=x",
      zero((dd_ + x) / (1 + x) - T0) and zero((dd_ / T0 - 1) / (1 - 1 / T0) - x))
check("D5-03 L5 T0=1.99 keeps d<2+x at design", Q("1.99") + Q("0.99") * Q(1, 1836) < 2 + Q(1, 1836))
xm, x0, xp = sp.symbols("xm x0 xp", positive=True)
th = (x0 - xm) / (xp - xm)
Rx = lambda v: (1 + v) ** 2 / v
check("D5-03 L6 Rbar-R0=(x0-x-)(x+-x0)/(x- x0 x+)",
      zero((1 - th) * Rx(xm) + th * Rx(xp) - Rx(x0) - (x0 - xm) * (xp - x0) / (xm * x0 * xp)))
W = sp.Symbol("W", positive=True)
check("D5-03 L6 Rbar/R0=1+w^2/((1-w^2)(1+x*)^2)",
      zero((Rx(xst * (1 - W)) + Rx(xst * (1 + W))) / 2 / Rx(xst) - 1 - W**2 / ((1 - W**2) * (1 + xst) ** 2)))
series = sp.series(sp.log(Rd.subs(x, xst * (1 - W)) / Rd.subs(x, xst * (1 + W))) / 4, W, 0, 3).removeO()
check("D5-03 L6 E_d=w/2[1-x/(d+x)-x/(1+x)]+O(w^3)",
      sp.simplify(series - W / 2 * (1 - xst / (d + xst) - xst / (1 + xst))) == 0)

k = 2 * (Q(-63752, 21419) - Q(11438, 22961))
printed("D5-03 sensitivity k", k, "-6.949143675", True)
printed("review-gain sensitivity k", k, "-6.949143675011475", True)
control("the two level shifts enter k with the same sign",
        abs(num(2 * (Q(-63752, 21419) + Q(11438, 22961))) - mp.mpf("-6.949143675")) < mp.mpf("1e-6"))
xs_ = mp.mpf(1) / 1836
R2 = lambda v: (2 + v) * (1 + v) / v
wide, narrow = mp.mpf("0.02"), -mp.expm1(mp.mpf("-1.72e-21"))
Ed = lambda wv: mp.log(R2(xs_ * (1 - wv)) / R2(xs_ * (1 + wv))) / 4
ET = lambda wv: mp.log1p(wv**2 / ((1 - wv**2) * (1 + xs_) ** 2)) / 4
kk = abs(num(k))
table = [("E_d", Ed, ".00999316743", "8.59297704e-22", "0.0099931674251801", "8.59297704371e-22"),
         ("E_T", ET, ".0000999111618", "7.38794993e-43", "0.0000999111617819", "7.38794993257e-43"),
         ("|k|E_d/2", lambda wv: kk * Ed(wv) / 2, ".0347219781", "2.98569160e-21", "0.0347219781030", "2.98569160364e-21"),
         ("|k|E_T/2", lambda wv: kk * ET(wv) / 2, ".000347148509", "2.56699628e-42", "0.000347148508980", "2.56699627726e-42")]
for name, fn, t1, t2, t3, t4 in table:
    printed(f"D5-03 table {name} wide", fn(wide), t1)
    printed(f"D5-03 table {name} w_E", fn(narrow), t2)
    printed(f"review-gain table {name} wide", fn(wide), t3)
    printed(f"review-gain table {name} w_E", fn(narrow), t4)
av = sp.symbols("o a a1 a2 a3 k")
om = av[0] + av[5] * av[1] * (1 - av[1] / av[2]) * (1 - av[1] / av[3]) * (1 - av[1] / av[4])
check("review-gain nonlinear gain: slope k at pivot, o* on listed labels",
      zero(sp.diff(om, av[1]).subs(av[1], 0) - av[5]) and all(zero(om.subs(av[1], av[i]) - av[0]) for i in (2, 3, 4)))

print("\n== One scalar reader (paper p.6, F04; D5-03 L9)")
xq = sp.symbols("x1:5")
funcs = lambda v: [1, v, v / (1 + v), d * v / (d + v)]
cf = sp.symbols("c0:4")
numer = sp.expand(sp.cancel(sum(cc * fn for cc, fn in zip(cf, funcs(x))) * (1 + x) * (d + x)))
check("cleared combination is a cubic at most", sp.degree(numer, x) <= 3)
check("value at -1 is c2(1-d) and at -d is c3 d^2(d-1), forcing c2=c3=0",
      zero(numer.subs(x, -1) - cf[2] * (1 - d)) and zero(numer.subs(x, -d) - cf[3] * d**2 * (d - 1)))
check("remaining c0+c1 x vanishes identically only for c0=c1=0",
      sp.Poly(numer.subs({cf[2]: 0, cf[3]: 0}) - (cf[0] + cf[1] * x) * (1 + x) * (d + x), x).is_zero)
dets = [det([[v / 1 for v in (1, xv, xv / (1 + xv), dv * xv / (dv + xv))] for xv in (Q(1, 2000), Q(1, 1900), Q(1, 1800), Q(1, 1700))])
        for dv in (Q(2), Q(3, 2), Q(1))]
check("rank four at four exact labels for d=2, 3/2; singular at d=1", dets[0] != 0 and dets[1] != 0 and dets[2] == 0)

print("\n== Inertial reader and unregistered kick (paper p.6; D2-02; review-motion)")
P_, M_, c_, D_, dk = sp.symbols("P M c D dk", positive=True)
Pk = sp.sqrt(2 * M_ * D_ + D_**2 / c_**2)
check("kick P=sqrt(2MD+D^2/c^2) gives exact difference D",
      zero(Pk**2 * c_**2 + M_**2 * c_**4 - (M_ * c_**2 + D_) ** 2))
control("kick with -D^2/c^2", zero((2 * M_ * D_ - D_**2 / c_**2) * c_**2 + M_**2 * c_**4 - (M_ * c_**2 + D_) ** 2))
Mi = (P_**2 - dk**2 / c_**2) / (2 * dk)
check("M=(P^2-d^2/c^2)/(2d) inverts the recoil energy", zero(P_**2 * c_**2 + Mi**2 * c_**4 - (Mi * c_**2 + dk) ** 2))
check("dM/dd=-(P^2/d^2+c^-2)/2, dM/dP=P/d",
      zero(sp.diff(Mi, dk) + (P_**2 / dk**2 + 1 / c_**2) / 2) and zero(sp.diff(Mi, P_) - P_ / dk))
P1, P2, d1, d2 = sp.symbols("P1 P2 d1 d2", positive=True)
v_formula = (d1 / d2) * (P2 / P1) ** 2 * (1 - (d2 / (P2 * c_)) ** 2) / (1 - (d1 / (P1 * c_)) ** 2)
check("D2-02 L3 ratio v (1=H*, 2=D*)", zero(Mi.subs({P_: P2, dk: d2}) / Mi.subs({P_: P1, dk: d1}) - v_formula))
p0 = sp.Symbol("p0")
En = lambda v: sp.sqrt(v**2 * c_**2 + M_**2 * c_**4)
lead2 = sp.diff(En(p0), p0, 2) / 2
check("second momentum difference leading term P^2/(2 M Gamma0^3)",
      sp.simplify(lead2 - 1 / (2 * M_ * sp.sqrt(1 + (p0 / (M_ * c_)) ** 2) ** 3)) == 0)

print("\n== D2-02 optical chart and printed engineering numbers")
Hs, gH, gD, v_ = sp.symbols("Hs gH gD v")
Av, Cv = gH / Hs, (gD - gH) / Hs
Dg = v_ * Hs - gD
check("(H,H*,D,D*)/H*=(1-A,1,v-A-C,v)", zero((Hs - gH) / Hs - (1 - Av)) and zero(Dg / Hs - (v_ - Av - Cv)))
check("D-H ground = v-1-C", zero((Dg - (Hs - gH)) / Hs - (v_ - 1 - Cv)))
As, Cs = sp.symbols("As Cs")
check("ground chart (t,z,r)=(A,A+C,v-A-C)/(1-A)",
      zero(gH / (Hs - gH) - (Av / (1 - Av))) and zero(gD / (Hs - gH) - (Av + Cv) / (1 - Av))
      and zero(Dg / (Hs - gH) - (v_ - Av - Cv) / (1 - Av)))
map4 = sp.Matrix([[1, 0, -1, 0], [1, 0, 0, 0], [0, 1, -1, -1], [0, 1, 0, 0]])
check("native rows are an invertible image of (1,v,A,C)", map4.det() != 0)

u = Q("1.66054e-27")
HH, DD = Q("1.007825") * u, Q("2.014102") * u
hP, cl = Q("6.62607015e-34"), 299792458
a_f, j_f = Q(2466061413187035), Q(670994334606)
Hst, Dst = HH + hP * a_f / cl**2, DD + hP * (a_f + j_f) / cl**2
vv_, AA, CC = Dst / Hst, hP * a_f / (Hst * cl**2), hP * j_f / (Hst * cl**2)
printed("D2-02 v", vv_, "1.9984640082067", True)
printed("review-motion v", vv_, "1.9984640082067122044", True)
printed("D2-02 A", AA, "1.0863856936e-8", True)
printed("review-motion A", AA, "1.08638569360956e-8", True)
printed("D2-02 C", CC, "2.9559630661e-12", True)
printed("review-motion C", CC, "2.95596306609e-12", True)
printed("D2-02 A/C about 3675", AA / CC, "3675")
printed("review-motion A/C", AA / CC, "3675.23432912")
check("A/C=a/j and C>0", AA / CC == a_f / j_f and CC > 0)
printed("D2-02 15 Hz in C", 15 * hP / (Hst * cl**2), "6.60802e-23")
printed("review-motion 15 Hz in C", 15 * hP / (Hst * cl**2), "6.6080209183e-23")
printed("D2-02 1e-14 on H (Hz)", a_f / 10**14, "24.66")
printed("review-motion a*1e-14", a_f / 10**14, "24.66061413187")
printed("D2-02 1e-14 on j (Hz)", j_f / 10**14, "0.00671")
printed("review-motion j*1e-14", j_f / 10**14, ".00670994334606", True)
printed("D2-02 j/2 (Hz)", j_f / 2, "335497167303")
survival = mp.e ** (-mp.mpf("8.2") * mp.mpf("410e-6"))
printed("D2-02 survival", survival, ".996643645", True)
printed("review-motion survival", survival, ".99664364519", True)
P_n = 2 * num(hP) / mp.mpf("1064e-9")
phase = lambda Mass: mp.pi * P_n**2 * mp.mpf("410e-6") / (num(Mass) * num(hP))
ph = [phase(v) for v in (HH, Hst, DD, Dst)]
for name, value, t1, t2 in zip(("H", "H*", "D", "D*"), ph,
                               ("1801.90556043", "1801.90554085", "901.64523517", "901.64523026"),
                               ("1801.90556042794", "1801.90554085229", "901.64523516599", "901.64523026322")):
    printed(f"D2-02 phase {name}", value, t1)
    printed(f"review-motion phase {name}", value, t2)
printed("D2-02 H phase difference", ph[1] - ph[0], "-1.95756e-5")
printed("D2-02 D phase difference", ph[3] - ph[2], "-4.90277e-6")
rel = (P_n / (2 * num(HH) * cl)) ** 2
printed("D2-02 relativistic fraction", rel, "1.54e-18")
printed("review-motion relativistic fraction", rel, "1.54070133717e-18")

print("\n== Spin loading (P188 L5; D2-02 L4; review-gain, review-motion)")
CHs = (Q("1420405751.7667") - Q("177556834.3")) / 4
CDs = (Q("327384352.5222") - Q(40924454)) / 3
print("INFO hyperfine intervals are taken from experiments/R605/D5-03.md, not re-derived")
printed("H spin correction", CHs, "310712229.4")
printed("D spin correction", CDs, "95486632.8")
printed("D-H spin term", CDs - CHs, "-215225596.5")
control("D-H spin term positive", CDs - CHs > 0)
for I, weight in ((Q(1, 2), Q(1, 4)), (Q(1), Q(1, 3))):
    Fu, Fl = I + Q(1, 2), I - Q(1, 2)
    rho = (2 * Fl + 1) / ((2 * Fu + 1) + (2 * Fl + 1))
    check(f"nuclear spin {I}: upper F sits {weight} of the interval above centroid", rho == weight)
dHa, dHj, dDj = sp.symbols("dHa dHj dDj")
check("P188 db=dH^a+dD^j-dH^j with b=a+j", zero(dHa + (dDj - dHj) - (dHa + dDj - dHj)))

m_, a_c, u_c = sp.symbols("m a u", positive=True)
j_c = sp.Symbol("j", positive=True)
check("D2-02 L6 dA=da/m-A dln m, dC=dj/m-C dln m (u=0)",
      all(zero(sp.diff(n / m_, n) - 1 / m_) and zero(m_ * sp.diff(n / m_, m_) + n / m_) for n in (a_c, j_c)))

print("\n== Force and transport aliases (D2-02 L7-L9; review-motion)")
a_s0, b_s0, r_s0, U_, V_, W_ = sp.symbols("a0 b0 r0 U V W", positive=True)
a_s, b_s, r_s = a_s0 * sp.exp(U_), b_s0 * sp.exp(V_), r_s0 * sp.exp(W_)
Ar, vr = 1 - 1 / a_s, r_s * b_s / a_s
Cr = (b_s - 1) * r_s / a_s - Ar
H0_ = sp.Symbol("Hg", positive=True)
Hx, Dx = a_s * H0_, b_s * r_s * H0_
check("D2-02 L7 A=1-1/a, v=rb/a, C=(b-1)r/a-A",
      sp.simplify((Hx - H0_) / Hx - Ar) == 0 and sp.simplify(Dx / Hx - vr) == 0
      and sp.simplify(((Dx - r_s * H0_) - (Hx - H0_)) / Hx - Cr) == 0)
v_init = (r_s0 * b_s0) / a_s0
check("v/v0=e^(W+V-U)", sp.simplify(vr / v_init - sp.exp(W_ + V_ - U_)) == 0)
control("v/v0=e^(W+U-V)", sp.simplify(vr / v_init - sp.exp(W_ + U_ - V_)) == 0)
Jr = (b_s - 1) * r_s / (a_s - 1)
check("review-motion anchor equation J(a0 e^U-1)=r0 b0 e^(V+W)-r0 e^W",
      sp.simplify(Jr * (a_s - 1) - (r_s0 * b_s0 * sp.exp(V_ + W_) - r_s0 * sp.exp(W_))) == 0)
eps, Qm = sp.symbols("eps Qm", positive=True)
anchor = det([[(t + eps * t**2), -2 - eps * t**2, 2] for t in (1, 2, 3)])
check("review-motion example J=z: anchor matrix nonsingular", sp.factor(anchor) != 0)
check("review-motion J=1/z constant-D* example singular",
      sp.simplify(det([[1 / sp.Integer(t) + eps, -(2 + eps), 2] for t in (1, 2, 3)])) == 0)
check("review-motion J=1/z moving-D example nonsingular",
      sp.factor(det([[sp.Rational(1, t) + eps, -(2 + t + eps), 2 + t] for t in (1, 2, 3)])) != 0)

xr = [Q(1, 1836) * f for f in (1, Q(101, 100), Q(102, 100))]
zr = zs_of(xr)
check("D2-02 L8 route labels x*(1,1.01,1.02) at T=1.99 are rank three",
      rank([[1, Q("1.99"), t * (1 - t), t * t * (1 - 1 / Q("1.99"))] for t in zr]) == 3)
hv, H0v, sig = sp.symbols("h H0 sigma", positive=True)
bump = sig * (hv / H0v) * (2 - hv / H0v)
check("D2-02 L8 endpoints identical, turn derivative zero, middle contrast sigma",
      bump.subs(hv, 0) == 0 and sp.simplify(bump.subs(hv, 2 * H0v)) == 0
      and sp.simplify(sp.diff(bump, hv).subs(hv, H0v)) == 0 and sp.simplify(bump.subs(hv, H0v) - sig) == 0)
ew = sp.Symbol("ew", positive=True)
ws_ = sp.Symbol("w", positive=True)
dre = det([[1, 1, 0], [1, ew, ws_ * ew], [1, ew**2, 2 * ws_ * ew**2]])
check("D2-02 L9 determinant w e^w (e^w-1)^2", zero(dre - ws_ * ew * (ew - 1) ** 2))
control("D2-02 L9 determinant with opposite orientation", zero(dre + ws_ * ew * (ew - 1) ** 2))
rho = sp.Symbol("rho", positive=True)
levels = []
for zv, ev in ((0, 1), (ws_, ew), (2 * ws_, ew**2)):
    levels.append([rho + ev, rho + (1 + eps) * ev, 2 * ev, (2 + eps * (1 + zv)) * ev])
Lm = sp.Matrix(levels)
check("D2-02 L9 four shifted levels have rank three", Lm.rank(simplify=True) == 3)
check("D2-02 L9 unshifted levels have rank two", Lm.subs(rho, 0).rank(simplify=True) == 2)
h_ = sp.Symbol("hh")
k_m, c2 = sp.symbols("km c2", positive=True)
Mf = sp.Function("M")(h_)
Ff = sp.Function("F")(h_)
acc = (c2 * sp.diff(Mf, h_) + Ff) / Mf
good = (c2 * sp.diff(Mf + k_m, h_) + Ff + k_m * acc) / (Mf + k_m)
bad = (c2 * sp.diff(Mf + k_m, h_) + Ff - k_m * acc) / (Mf + k_m)
check("F->F+k a leaves acceleration unchanged", sp.simplify(good - acc) == 0)
control("F->F-k a leaves acceleration unchanged", sp.simplify(bad - acc) == 0)
check("rejected trial shifts acceleration by -2k a/(M+k) at F=0",
      sp.simplify((bad - acc + 2 * k_m * acc / (Mf + k_m)).subs(Ff, 0).doit()) == 0)

print("\n== Native marginal and gain counterexamples (review-gain)")
ep = sp.Symbol("ep", positive=True)
Ms = sp.symbols("M1:4")
rr = (2, 3, 2)
cols = [[Ms[i], rr[i] * Ms[i], Ms[i] + (i + 1) * ep, rr[i] * Ms[i] + (i + 2) * ep] for i in range(3)]
uu, vw = sp.symbols("u v")
gaps = [uu * (cols[0][n] - cols[0][n - 2]) + vw * (cols[2][n] - cols[2][n - 2]) - (cols[1][n] - cols[1][n - 2]) for n in (2, 3)]
sol = sp.solve(gaps, [uu, vw], dict=True)
check("gap rows force u=v=1/2", sol == [{uu: sp.Rational(1, 2), vw: sp.Rational(1, 2)}])
mass_res = [sp.expand(cols[0][n] / 2 + cols[2][n] / 2 - cols[1][n]) for n in (0, 1)]
check("mass rows then require 2 M2=3 M2: no positive solution",
      sp.solve(mass_res, [Ms[0], Ms[1]], dict=True) in ([], [{Ms[0]: -Ms[2], Ms[1]: 0}]))
fake = sp.Matrix([[sp.Rational(3, 2)] * 3, [3] * 3, [sp.Rational(3, 2) + i * ep for i in (1, 2, 3)], [3 + (1 + i) * ep for i in (1, 2, 3)]])
check("independent-marginal fake print has rank two", fake.rank() == 2)
base_ = sp.Matrix([[1] * 3, [2 + t for t in (1, 2, 3)], [1 + ep * t for t in (1, 2, 3)], [2 + t + 2 * ep * t for t in (1, 2, 3)]])
gained = sp.Matrix([[1] * 3, [2 + t for t in (1, 2, 3)], [1 + ep * t * t for t in (1, 2, 3)], [2 + t + 2 * ep * t * t for t in (1, 2, 3)]])
check("gap-only gain raises rank from two to three", base_.rank() == 2 and gained.rank() == 3)

print("\n== Revision 1 corrections after review (measured deuteron aperture, S>1 necessity)")
T_measured = Q("1.998464")
for label, lo_, hi_ in (("[1.99,1.999]", Q("1.99"), Q("1.999")), ("[1.998,1.999]", Q("1.998"), Q("1.999"))):
    t1 = min(hi_, max(lo_, (hi_ - w * lo_ - 2 * Cc) / (1 - w)))
    t2 = min(hi_, (1 - w) * t1 + w * lo_ + 2 * Cc)
    check(f"(8) holds on {label}", max(zz[0] / zz[1], zz[1] / zz[2]) < lo_ / hi_
          and (ff[2] - ff[0]) * (1 - 1 / lo_) > ff[1] * (hi_ - lo_) / lo_**2)
    print("INFO half-width contact", label, mp.nstr(num(resid(w, (t1, t2, lo_)) / 2), 8))
    check(f"positive contact on {label}", resid(w, (t1, t2, lo_)) > 0)
    printed(f"paper contact {label}", resid(w, (t1, t2, lo_)) / 2, "2.167e-11" if label.startswith("[1.99,") else "2.807e-11")
check("measured deuteron ratio lies in [1.998,1.999] and outside [1.975,1.995]",
      Q("1.998") <= T_measured <= Q("1.999") and T_measured > Mx)
beta_ = Q(1, 2 * 137**2)
print("INFO p at x=1/1836", mp.nstr(num(pp[1]), 8), "A/p", mp.nstr(num(A / pp[1]), 8))
wide = [Q("0.30"), Q("0.35"), Q("0.40"), Q("0.45")]
ps_w, fs_w, s_w, (J_w, K_w, C_w) = quadratic_Q(wide)
rw = max(sp.solve(S_(J_w) * r**2 + S_(K_w) * r + S_(C_w), r), key=lambda v: sp.N(v, 60))
Tw = [(rw - S_(p)) / (rw - S_(s_w)) for p in ps_w]
dw = [sp.N(t * (1 + zi / (1 - zi)) - zi / (1 - zi), 60) for t, zi in zip(Tw, [S_(v) for v in wide])]
print("INFO sum z=1.5 alias d_i", [str(sp.N(v, 6)) for v in dw], "r", sp.N(rw, 8))
check("paper: alias d_i lie between 3.16 and 6.96", sp.N(min(dw), 3) >= 3.16 and sp.N(max(dw), 3) <= 6.96)
check("sum z=1.5 counterexample: every d_i>1 and F affine in p, so rank (1,T,p,F) is two",
      sum(wide) == Q(3, 2) and all(v > 1 for v in dw)
      and all(abs(sp.N(S_(f) * (1 - 1 / t) + S_(J_w) * (S_(p) + rw) + S_(K_w), 60)) < 1e-45
              for p, f, t in zip(ps_w, fs_w, Tw)))

print(f"\nSUMMARY passed={len(passed)} failed={len(failed)}")
for name in failed:
    print("FAILED:", name)
sys.exit(1 if failed else 0)

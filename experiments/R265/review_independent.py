"""Independent exact checks for the R265 review. Imports none of the author's code."""
import sympy as sp

R = sp.Rational
th, ph = sp.symbols("theta phi", real=True)


def sphere(expr):
    """Average over S^2 by explicit integration (u = cos theta)."""
    n1, n2, n3 = sp.symbols("n1 n2 n3")
    total = 0
    for (a, b, c), cf in sp.Poly(sp.expand(expr), n1, n2, n3).terms():
        az = sp.integrate(sp.cos(ph)**a*sp.sin(ph)**b, (ph, 0, 2*sp.pi))
        if az == 0:
            continue
        u = sp.symbols("u")
        pol = sp.integrate(sp.expand((1 - u**2)**R(a + b, 2))*u**c, (u, -1, 1))
        total += cf*az*pol/(4*sp.pi)
    return sp.expand(total)


n = sp.Matrix(sp.symbols("n1 n2 n3"))
a, b, c, d, e, s = sp.symbols("a b c d e s")
A = sp.Matrix([[a, c, d], [c, b, e], [d, e, -a - b]])
S = A + sp.eye(3)*s/3
QQ = sum(x*x for x in A)

# 1. TT average: 2/5 of the trace-free part; the trace drops out. |n|^2 = 1 is used.
Sn = S*n
nSn = (n.T*Sn)[0]
tr = S.trace()
full = sum(x*x for x in S) - 2*(Sn.T*Sn)[0] + nSn**2/2 + tr*nSn - tr**2/2
tt = sphere(full)
assert sp.expand(tt - R(2, 5)*QQ) == 0
# flux: c^3/(32 pi G) (4G/c^4 r)^2 r^2 4pi <|Lambda S|^2>, S = Qddot/2
assert R(1, 32)*16*4*R(2, 5)*R(1, 4) == R(1, 5)

# 2. scalar coupled to the trace: 1/30 and 1/9; to rest mass only: 1/30 and 1/36
trace_src = sphere((tr - nSn)**2)/4          # factor 1/4 from S = Iddot/2
assert sp.expand(trace_src - QQ/30 - s**2/9) == 0
rest_src = sphere(nSn**2)/4
assert sp.expand(rest_src - QQ/30 - s**2/36) == 0
assert sp.expand(rest_src - trace_src) != 0   # control: the coupling choice matters
# dipole
assert sphere((n.T*sp.Matrix([a, b, c]))[0]**2) == (a*a + b*b + c*c)/3

# 3. massive tensor, built from helicity 2 (massless value) plus helicity 0,
# a scalar with one third of the tensor's static strength, coupled to the trace
quad = R(1, 5) + R(1, 3)*R(1, 30)
assert quad/R(1, 5) == R(19, 18)
assert R(3, 4)*R(19, 18) == R(19, 24)
assert R(1, 3)*R(1, 9) == R(1, 27)            # pulsation term at equal tensor coupling
# extra scalar with equal charges alpha
al = sp.symbols("alpha", positive=True)
assert sp.simplify((R(1, 5) + al**2/30)/(1 + al**2)*5 - (1 + al**2/6)/(1 + al**2)) == 0

# 4. D dimensions: TT fraction from the fourth and second sphere moments,
# 1 - 2/D + (1 - 1/(D-1)) * 2/(D(D+2)) for trace-free S
D = sp.symbols("D")
frac = 1 - 2/D + (1 - 1/(D - 1))*2/(D*(D + 2))
assert sp.factor(frac - (D - 2)*(D + 1)/((D - 1)*(D + 2))) == 0
assert frac.subs(D, 3) == R(2, 5) and frac.subs(D, 4) > 0 and frac.subs(D, 2) == 0
# omega power: omega (from dH/dt) * omega^(D-2) (Im Green function) * (omega^2)^2
assert sp.expand(1 + (D - 2) + 4 - (D + 3)) == 0

# 5. circular and eccentric binary, G = mu = M = p = c = 1, parameter = true anomaly
ec, f = sp.symbols("e f")
r = 1/(1 + ec*sp.cos(f))
x, y = r*sp.cos(f), r*sp.sin(f)
rate = (1 + ec*sp.cos(f))**2                  # df/dt


def dt3(q):
    for _ in range(3):
        q = sp.cancel(sp.together(rate*sp.diff(q, f)))
    return q


xx, yy, xy = dt3(x*x), dt3(y*y), dt3(x*y)
t3 = xx + yy
norm = (xx - t3/3)**2 + (yy - t3/3)**2 + (t3/3)**2 + 2*xy**2
integrand = sp.cancel(sp.together(norm/rate))
C, Sx = sp.symbols("C Sx")
poly = sp.together(integrand.subs({sp.cos(f): C, sp.sin(f): Sx}))
num, den = sp.fraction(sp.cancel(poly))
assert not den.has(C, Sx)
integral = 0
for (i, j), cf in sp.Poly(num, C, Sx).terms():
    if i % 2 or j % 2:
        continue
    integral += cf*2*sp.pi*sp.factorial2(i - 1)*sp.factorial2(j - 1)/sp.factorial2(i + j)
integral = integral/den
axis = 1/(1 - ec**2)
period = 2*sp.pi*axis**R(3, 2)
F = (1 + R(73, 24)*ec**2 + R(37, 96)*ec**4)/(1 - ec**2)**R(7, 2)
circ = R(32, 5)/axis**5
for val in [0, R(1, 3), R(3, 5), R(5, 13)]:
    got = (integral/period/5/circ/F).subs(ec, val)
    assert sp.simplify(got - 1) == 0
# period derivative coefficient: -3/2 * (-64/5) = 96/5, times 2 pi
assert R(96, 5)*2 == R(192, 5)

# 6. fast/higher-multipole witness with compact support, as the note now uses:
# f_ij = M_ij g(t) z b(r), b = (1 - r^2)^4 in the unit ball (d = 1)
rr = sp.symbols("r", positive=True)
bump = (1 - rr**2)**4
int_zzb = 4*sp.pi/3*sp.integrate(rr**4*bump, (rr, 0, 1))   # int z^2 b
assert int_zzb > 0          # so ftilde = -i k_z int z^2 b + ... , TT radiation
# int z b = 0 by parity, hence int T00 x_i x_j = 2 int f_ij = 0
assert sp.integrate(sp.cos(th)*sp.sin(th), (th, 0, sp.pi)) == 0

# 7. matter stress alone gives half the oscillating part of int T_xx (circular orbit)
w, t = sp.symbols("omega t")
matter = sp.diff(sp.cos(w*t), t)**2                      # v_x v_x
virial = sp.diff(sp.cos(w*t)**2, t, 2)/2                 # (x x)'' / 2
assert sp.simplify(matter - w**2/2 - virial/2) == 0

# 8. published numbers (opened texts)
assert abs(R(-2398, 1000)/R(-240263, 100000) - R(9983, 10000)) < R(5, 10**4)
assert abs((R(-259, 10) - R(-277, 10)) - R(2, 1)) == R(1, 5)   # 1.8 against quoted 2.0
assert abs(R(19, 24) - R(9983, 10000)) > 100*R(16, 10000)

# 9. second round: dust bound. d_x d_y (z b) = 48 x y z (1 - r^2)^2,
# so T00 is bounded by a constant times the dust profile (1 - r^2)^2
X, Y, Z = sp.symbols("X Y Z")
u = 1 - X**2 - Y**2 - Z**2
assert sp.expand(sp.diff(Z*u**4, X, Y) - 48*X*Y*Z*u**2) == 0

# 10. second round: R + a R^2 (or any added scalar of strength 1/3 and mass m).
# Static force between slow bodies, in units of the long-range G:
mr = sp.symbols("mr", positive=True)
force = 1 + R(1, 3)*(1 + mr)*sp.exp(-mr)
assert sp.limit(force, mr, 0) == R(4, 3) and sp.limit(force, mr, sp.oo) == 1
# radiation above threshold needs m c << omega/c * hbar, and slow motion d << c/omega,
# hence m d << 1: the source itself feels 4G/3
ratio_longrange = (R(1, 5) + R(1, 3)*R(1, 30))/R(1, 5)
assert ratio_longrange == R(19, 18)
assert ratio_longrange/sp.limit(force, mr, 0) == R(19, 24)

print("PASS R265 review")

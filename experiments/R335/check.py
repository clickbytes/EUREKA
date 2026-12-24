"""R335 exact identities and constants for the fall lemma. No simulation."""
import sympy as sp
from mpmath import mp, mpf, sqrt, quad, exp, log

mp.dps = 30
# 1. identities: from the Friedmann equation, matter laws and u' = g - 3 H u
t, g, eps, V0, m, r = sp.symbols("t g eps V0 m r")
a, phi = sp.Function("a")(t), sp.Function("phi")(t)
u, H = phi.diff(t), a.diff(t) / a
V = V0 - g * phi
rm, rr = m / a**3, r / a**4
rho = rm + rr + u**2 / 2 + V
fld = {phi.diff(t, 2): g - 3 * H * u}
# acceleration obtained by differentiating a'^2 = rho a^2/3 - eps
addot = sp.diff(rho * a**2 / 3 - eps, t).subs(fld) / (2 * a.diff(t))
assert sp.simplify(addot + a * (rm + 2 * rr + 2 * u**2 - 2 * V) / 6) == 0
assert sp.simplify(sp.diff(rho, t).subs(fld) + 3 * H * (rm + sp.Rational(4, 3) * rr + u**2)) == 0
on = {V0: 3 * (a.diff(t) ** 2 + eps) / a**2 - rm - rr - u**2 / 2 + g * phi}
Hdot = addot / a - H**2
assert sp.simplify((Hdot + (rm + sp.Rational(4, 3) * rr + u**2) / 2 - eps / a**2).subs(on)) == 0
assert sp.simplify(sp.diff(a**3 * u, t).subs(fld) - g * a**3) == 0
assert sp.simplify(sp.diff(u**2 / 2 + V, t).subs(fld) + 3 * H * u**2) == 0

# 2. lemma constants
s, v, e, G = sp.symbols("s v e G", positive=True)
h = sp.sqrt(G / 12)
assert sp.simplify(G - 3 * h * sp.sqrt(G / 3) - G / 2) == 0      # u' >= g/2 up to sqrt(g/3)
assert sp.simplify(G / (6 * h) - sp.sqrt(G / 3)) == 0
tau = 1 / sp.sqrt(G)
assert float((G * tau / 2 / sp.sqrt(G / 3)).subs(G, 1)) < 1     # still on the linear branch
assert sp.simplify(G * sp.integrate(G * s / 2, (s, 0, tau)) - G / 4) == 0   # V falls by g/4
assert sp.simplify(12 / G * sp.integrate(e - v**2, (v, -sp.sqrt(e), sp.sqrt(e))) - 16 * e**sp.Rational(3, 2) / G) == 0
lnr = float(sp.simplify(h * (tau + sp.sqrt(12 / G))))
assert lnr < 1.289 and float(sp.exp(lnr)) < 3.63
x = sp.symbols("x")
assert sp.expand((x + 1) ** 3 - 1 - 3 * x - x**2 * (x + 3)) == 0

# 3. today's numbers
E, Or = mpf("0.0031"), mpf("9.2e-5")
Omlo, Omhi = mpf("0.29"), mpf("0.345")
rlo, rhi = 3 * (1 - Omhi - Or), 3 * (1 + E - Omlo - Or)
Vlo, u1 = mpf("0.95") * rlo, sqrt(mpf("0.1") * rhi)
assert Vlo > 1.86 and u1 < 0.464
# slope: a^2/H grows with a, so a left sum is a lower bound of the integral
def Hup(a):
    return sqrt(Or / a**4 + Omhi / a**3 + rhi / 3 * a ** mpf("-0.3"))
N = 400
pts = [mpf("0.5") + mpf("0.5") * i / N for i in range(N + 1)]
f = [p**2 / Hup(p) for p in pts]
assert all(f[i] < f[i + 1] for i in range(N))
I = sum(f[:-1]) * mpf("0.5") / N
uh = sqrt(mpf("0.1") * rhi * mpf(2) ** mpf("0.3"))
gmax = (u1 + uh / 8) / I
assert gmax < 2.5 and gmax / 4 < 0.63 < Vlo

# 4. small slope g < g0
g0 = mpf("0.08")
assert g0 >= 24 * E and g0 / 4 < mpf("0.9")
assert sqrt(mpf("0.3") - E) > mpf("0.54") and 3 * mpf("0.54") >= mpf("1.62")
tmin = ((Vlo - mpf("0.9")) / g0 - mpf("0.464") / mpf("1.62")) * mpf("1.62") / g0
assert Vlo - mpf("0.9") > 0.96 and tmin * g0**2 > 1.5
assert mpf("0.54") * mpf("1.5") > mpf("0.8") and mpf("0.8") / g0**2 >= 125
# h a^3/4 against G at a = exp(0.8/g^2), in logs; the margin grows as g falls
for gg in [g0, g0 / 10, g0 / 100]:
    la, hh = mpf("0.8") / gg**2, sqrt(gg / 24)
    assert log(hh / 4) + 3 * la > log(2) + max(log(mpf("3.63") * E / sqrt(gg)) + la, log(16 * E**1.5 / gg))
    assert hh**2 / 1 > E * exp(-2 * la)

# 5. debt against gain
def cprime(ev, Om):
    OD = 1 + ev - Om - Or
    def f(a):
        q = sqrt(Or + Om * a**1 + OD * a**4 - ev * a * a)   # q = a a'
        return q - ev * a * a / q
    return quad(f, [0, mpf("0.001"), 1])
c = cprime(E, Omlo)
assert c > 0.46 and all(cprime(ee, om) >= c for ee in [E, E / 3, mpf("1e-6")] for om in [Omlo, mpf("0.315"), Omhi])

def margin(ev, gg):
    hh = sqrt(gg / 24)
    A = mpf("3.63") * ev / sqrt(gg)
    B = A + 16 * ev ** mpf("1.5") / gg
    xs = max(mpf(0), A / (2 * hh))                       # minimiser of h x^2 - A x
    return cprime(ev, Omlo) - mpf("0.0001") - B - A * xs + hh * xs**2, B, A, hh

mg, B, A, hh = margin(E, g0)
assert B < 0.075 and A < 0.040 and hh > 0.057 and hh**2 >= E and mg > 0.3
for gg in [mpf("0.2"), mpf(1), gmax]:
    assert margin(E, gg)[0] >= mg
# negative control: at eps = 0.1 the same bound does not exclude the closure
assert margin(mpf("0.1"), 24 * mpf("0.1"))[0] < 0
# 6. negative control: closed dust plus a negative constant (field at rest, g = 0, turnaround a = 1,
# k = 1) does meet the closure, so the identity alone forbids nothing; the match and the slope do
def J(w):
    def f(th):                       # a = sin(th)^2, a adot^2 = (1 - a) Q(a); end term vanishes
        y = mp.sin(th) ** 2
        Q = 1 + w + w * y + w * y * y
        ad2 = (1 - y) * Q / y
        return y * (1 - ad2) * 2 * y / sqrt(Q)          # dt = 2 sin^2(th) dth / sqrt(Q)
    return quad(f, [0, mp.pi / 2])
assert J(mpf("0.5")) * J(mpf("1.5")) < 0
root = mp.findroot(J, (mpf("0.5"), mpf("1.5")), solver="anderson")
assert abs(root - mpf("0.938")) < mpf("0.001") and abs(J(root)) < mpf("1e-20")

# 7. F04 (any potential): identities and constants
ap = sp.symbols("ap")                                    # a'
A, P, Om, ee, a1 = sp.symbols("A P Om ee a1", positive=True)     # size, rho + p
rh = 3 * (ap**2 + ee) / A**2
acc = -A * P / 2 + (ap**2 + ee) / A
assert sp.simplify((sp.diff(rh, A) + sp.diff(rh, ap) * acc / ap) + 3 * P / A) == 0   # d rho/da
edge = Om / (4 * ee)
assert sp.simplify((-3 * Om / (2 * A**2) + 2 * ee / A + Om / A**2).subs(A, edge)) == 0
assert sp.simplify(ee / a1**2 + Om * (A**-3 - a1**-3) - (Om / A - ee - Om * A**2 / a1**3 + ee + ee * A**2 / a1**2) / A**2) == 0
assert sp.simplify((Om / A - Om / (8 * A) - Om / (8 * A)) - Om / (2 * A)) >= 0
Ob = mpf("0.29")
gain = mpf(4) / 3 * E ** mpf("1.5") / Ob
assert gain < mpf("8.0e-4") and Ob / (4 * E) > 23
assert sqrt(Ob / 2) * (mpf("0.5") ** mpf("1.5") - mpf("0.001") ** mpf("1.5")) > mpf("0.134")
top = Ob / (4 * E)
assert top ** mpf("1.5") < 114 < mpf("0.134") / mpf("8.0e-4")

print(f"g_max={float(gmax):.3f} c'={float(c):.4f} margin={float(mg):.3f}")
print("PASS R335")

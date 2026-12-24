"""R316: STO numbers that rest on N4 and N5, recomputed. Self-contained; stdlib and sympy. No simulation."""
import math
import sympy as sp

def close(a, b, rel=0.03):
    assert abs(a / b - 1) <= rel, (a, b)

# --- F01: Lange et al. 2021 (arXiv:2010.06620), units 1e-17 per year ---
R, sR = -3.1, 3.4                  # d ln(E3/Cs)/dt
a, sa = 0.10, 0.11                 # d ln alpha/dt
q, sq = 1.4, 0.9                   # kappa_q(Cs) d ln Xq/dt, Guena et al. (Ref. 8), as quoted by Lange
ka = -5.95 - 2.83                  # kappa_alpha(E3) - kappa_alpha(Cs)
kq = 0.002                         # kappa_q(Cs)
# baseline: the source's mu result -8(36)e-18
mu = R - ka * a + q
smu = math.sqrt(sR**2 + (ka * sa)**2 + sq**2)
close(mu, -0.8, 0.05); close(smu, 3.6, 0.02)
# the same for the potential row, units 1e-8
mu_u = -4 - ka * 1.4 + kq * (-210)
close(mu_u, 7, 0.15); close(math.sqrt(44**2 + (ka * 1.1)**2 + (kq * 230)**2), 45, 0.01)
# Guena: d ln(Rb/Cs) = -1.36(91)e-16 = (-0.019 - 0.002) x ; then kappa_q(Cs) x = 1.3e-17 (the 1.4e-17 subtracted)
x_rb, sx_rb = -13.6 / -0.021, 9.1 / 0.021            # units 1e-17
close(kq * x_rb, q, 0.1)

FP = {"old": 0.048, "f093": 0.093, "f109": 0.109}
def B_alpha_fixed(fp, n=2):
    return (abs(R) + n * sR) / (1 - fp + kq) * 1e-17
def B_alpha_data(fp, rho=0.0, n=2):
    c = R - ka * a
    s = math.sqrt(sR**2 + (ka * sa)**2 + 2 * rho * sR * ka * sa)
    return (abs(c) + n * s) / (1 - fp + kq) * 1e-17

B0 = (8e-18 + 2 * 36e-18) / (1 - 0.048)
close(B0, 8.4e-17, 0.005)
B = B_alpha_fixed(0.048)
close(B, 1.04e-16, 0.01); close(B_alpha_data(0.048), 9.7e-17, 0.01)
print("F01 B: printed %.3g; alpha fixed %.3g %.3g %.3g; alpha from data %.3g %.3g %.3g; rho=+-1 %.3g %.3g" % (
    B0, *(B_alpha_fixed(f) for f in FP.values()), *(B_alpha_data(f) for f in FP.values()),
    B_alpha_data(0.048, 1), B_alpha_data(0.048, -1)))
# adding Rb/Cs as a second datum on x changes nothing: its weight is below 1e-3
assert (sR / 0.954 / sx_rb)**2 < 1e-3

# --- F02: factor ---
F = {k: 1 - v for k, v in FP.items()}
quasar = {k: 5e-6 / f for k, f in F.items()}
close(quasar["old"], 5.3e-6, 0.01)
pot = {k: (7e-8 + 90e-8) / F[k] for k in F}
pot_new = (4 + 88) * 1e-8 / (1 - 0.048 + kq)
close(pot_new / pot["old"], 1, 0.07)
cmb = 0.0039 + 2 * 0.0074
close(cmb, 1.9e-2, 0.02)
print("F02 quasar", {k: "%.3g" % v for k, v in quasar.items()}, "potential %.3g -> %.3g; CMB %.3g" % (pot["old"], pot_new, cmb))

# --- F03: field normalisation ---
k, M, dp = sp.symbols("k M dphi", positive=True)
# (1/16 pi G)(R - 2 (dphi)^2) with M^2 = 1/(8 pi G): kinetic term M^2 (dphi)^2 = (1/2)(d chi)^2
chi = sp.solve(sp.Eq(M**2 * dp**2, k**2 / 2), k)[0]
assert sp.simplify(chi - sp.sqrt(2) * M * dp) == 0
D = 2.46e-12                      # N2 bound, STO value (2.5e-12 printed)
def n4(delta, chi_exc, norm=math.sqrt(2)):
    d_q = delta * norm / chi_exc
    return D / d_q, D / (0.093 * d_q**2)
old = n4(0.02, 1, 1.0); new = n4(0.02, 1)
close(old[0], 1.2e-10, 0.03); close(old[1], 7e-8, 0.06)
close(new[0], 8.7e-11); close(new[1], 3.3e-8)
close(old[0] / new[0], math.sqrt(2), 1e-9); close(old[1] / new[1], 2, 1e-9)
assert abs(n4(0.02, 1, 1.0)[1] / 3.3e-8 - 1) > 0.5   # negative control: no sqrt2 does not give the new value
print("F03 N4 old %.2g %.2g new %.2g %.2g; chi=0.1: %.2g %.2g" % (*old, *new, *n4(0.02, 0.1)))

# --- F04: N6 to N12 ---
H0, Om, Orad, Z = 67.4 / 977.8e9, 0.315, 9.1e-5, 1100.0
def H(z):
    return H0 * math.sqrt(Om * (1 + z)**3 + Orad * (1 + z)**4 + 1 - Om - Orad)
def age(z, n=4000):               # Simpson in u = ln(1+z) up to u = 30
    u0 = math.log1p(z); h = (30 - u0) / n
    f = lambda u: 1 / H(math.expm1(u))
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(u0 + i * h) for i in range(n + 1))
H_rec = H0 * math.sqrt(Om * (1 + Z)**3 + Orad * (1 + Z)**4)
t0, trec = age(0), age(Z)
EVY = 6.582119569e-16 / 3.15576e7

def n6_years(b):
    return 2 * math.sqrt(2) * (5e-12 / 4.707072615078) / 1.19e4 / b
def gamma_min(b, m, delta=1e-2):
    return 2 / (t0 - trec) * math.log(m * delta / (b * (1 + Z)**1.5))
def amp(b, z):
    return 1e-2 * ((1 + z) / (1 + Z))**1.5 * math.exp(-(age(z) - trec) * gamma_min(b, H_rec) / 2)
def shortfall(b, m):
    return math.log10(gamma_min(b, m) / m / ((m * EVY / 2.435e27)**2 / (64 * math.pi)))
def onset(m, xi):
    lo, hi = 0.0, 1e8
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if H(mid) < m / xi else (lo, mid)
    return lo
def window(b, xi):
    hi = xi * H(Z) * (1 - 1e-9)                       # m in 1/yr
    top = b * (1 + onset(hi, xi))**3 / hi
    if top < 1e-2:
        return None, top
    lo_m, hi_m = 1.01 * xi * H0, hi
    for _ in range(100):
        mid = math.sqrt(lo_m * hi_m)
        lo_m, hi_m = (mid, hi_m) if b * (1 + onset(mid, xi))**3 / mid < 1e-2 else (lo_m, mid)
    return (lo_m, hi), top

def block(b, quas):
    w, top = window(b, 1.5)
    out = dict(
        n6=n6_years(b), n6floor=b / (0.82e4 * 3.2e-18 / 1.19e4),
        trend=[x / b for x in (2.4e-16, 1.1e-16, 3.3e-16)],
        n7=b / H_rec * ((1 + Z)**1.5 + 1), n7b=b / (H0 * Om**0.5), n7c=b * t0,
        n8p=math.log(1e-2 * H0 / b) / math.log(1 + Z),
        n8att=b * (1 + Z)**0.75 / (math.sqrt(15) / 4 * H0),
        tmin=trec, tmax=1 / gamma_min(b, H_rec), q2=amp(b, 2), q42=amp(b, 4.2),
        gm=(gamma_min(b, H_rec) / H_rec, gamma_min(b, 0.1) / 0.1),
        n11=(shortfall(b, H_rec), shortfall(b, 0.1)),
        lo=w[0] * EVY, hi=w[1] * EVY, ratio=w[1] / w[0],
        today=b and (w[1] * 1e-2 / (1 + onset(w[1], 1.5))**3) / b,
        qmargin=quas / (1e-2 * ((1 + 4.2) / (1 + onset(w[0], 1.5)))**3),
        lo1=window(b, 1)[0][0] * EVY, hi1=window(b, 1)[0][1] * EVY,
        lo3=window(b, 3)[0][0] * EVY, hi3=window(b, 3)[0][1] * EVY,
        xiprod=top * 1.5)
    return out
O = block(B0, quasar["old"])
# baseline: the printed values
close(O["n6"], 3, 0.02); close(O["n6floor"], 38, 0.02); close(O["n7"], 1.9e-6); close(O["n7b"], 2.2e-6); close(O["n7c"], 1.2e-6, 0.05)
close(O["n8p"], 1.29, 0.01); close(O["n8att"], 2.4e-4); close(O["tmin"], 3.7e5, 0.03); close(O["tmax"], 8e8); close(O["q42"], 1.3e-6, 0.05)
close(O["lo"], 9.3e-30); close(O["hi"], 5.1e-29); close(O["ratio"], 5.5); close(O["today"], 0.22); close(O["qmargin"], 197)
close(O["n11"][0], 111, 0.01); close(O["n11"][1], 97, 0.01)
for name, b, qs in (("old", B0, quasar["old"]), ("alpha fixed", B, quasar["old"]), ("alpha data", B_alpha_data(0.048), quasar["old"]),
                    ("fp 0.109", B_alpha_fixed(0.109), quasar["f109"])):
    print("F04", name, block(b, qs))
N = block(B, quasar["old"])
assert N["n7"] < 3e-6 and N["n8att"] < 1e-2 and N["n8p"] > 0.75 and N["tmax"] > N["tmin"] and N["q42"] < quasar["old"]
assert N["lo"] < O["lo"] and N["hi"] == O["hi"] and N["qmargin"] > 50
# window closes where top shift 1e-2 is no longer reached: xi limit
for b, lim in ((B0, (6, 7)), (B, (8, 9))):
    assert window(b, lim[0])[0] is not None and window(b, lim[1])[0] is None
# N6 trend span (white noise, fixed cadence: T ~ b^(-2/3)) and L9 (potential row / free-fall bound)
span = [t * (B0 / B)**(2 / 3) for t in (8, 15)]
close(span[0], 7); close(span[1], 13)
close(pot["old"] / D, 4e5, 0.05); close(pot_new / D, 3.9e5, 0.01)
print("N6 span %.1f to %.1f months; L9 %.3g -> %.3g" % (*span, pot["old"] / D, pot_new / D))

# N10: d is the canonical coupling, ln(v/Lambda) = d chi/M
zp = 1 + Z
share = Om * zp**3 / (Om * zp**3 + Orad * zp**4) * (Om - 0.0493) / Om
d = 1e-2 / math.sqrt(6 * share * 0.038)
close(d, 0.026)
c_old, c_new = D / (0.093 * d**2), D / (0.093 * 2 * d**2)
close(c_old, 4e-8, 0.05); close(c_new, 2e-8, 0.05)
print("N10 d %.3g (d_q DD %.3g); cancellation %.3g -> %.3g; |d_g*| %.3g -> %.3g" % (d, d * 2**0.5, c_old, c_new, D / d, D / d / 2**0.5))
print("PASS R316")

"""R331: exact checks. hbar = c = 1, signature -+++, flat FRW a(eta), M = reduced Planck mass."""
import sympy as sp

e = sp.Symbol("eta", positive=True)
M, b, lam, t, K, D, nu, m, rv = sp.symbols("M b lam t K Delta nu m rho_v", positive=True)
a, chi, phi = (sp.Function(n)(e) for n in ("a", "chi", "phi"))
R = 6 * a.diff(e, 2) / a**3

# 1. Conformally coupled scalar phi = chi/a: its equation loses a(eta).
def kg(f, xi):
    box = -(a**2 * f.diff(e)).diff(e) / a**4
    return box - xi * R * f - lam * f**3
flat = -(chi.diff(e, 2) + lam * chi**3) / a**3
assert sp.simplify(kg(chi / a, sp.Rational(1, 6)) - flat) == 0
assert sp.simplify(kg(chi / a, 0) - flat) != 0          # negative control: minimal coupling

# 2. Compensator gravity: phi^2 R/12 + (dphi)^2/2 depends on a*phi only, up to a total derivative.
L = a**4 * (phi**2 * R / 12) - a**2 * phi.diff(e)**2 / 2
total = (phi**2 * a * a.diff(e) / 2).diff(e)
assert sp.simplify(L - total + (a * phi).diff(e)**2 / 2) == 0
assert sp.simplify(-((a * sp.sqrt(6) * M).diff(e))**2 / 2 + 3 * M**2 * a.diff(e)**2) == 0

# 3. Einstein + traceless source: R = 0 gives a = b*eta, t = b*eta^2/2, H = 1/(2t).
aa = b * e
assert aa.diff(e, 2) == 0
tt = sp.integrate(aa, e)
assert tt == b * e**2 / 2
assert sp.simplify(aa.diff(e) / aa**2 - 1 / (2 * tt)) == 0
# Reduced action: scalar with xi = 1/6 is chi'^2/2 - lam chi^4/4 up to a total derivative.
f = chi / a
S = a**4 * (f.diff(e)**2 / (2 * a**2) - R * f**2 / 12 - lam * f**4 / 4)
red = chi.diff(e)**2 / 2 - lam * chi**4 / 4
assert sp.simplify(S - red + (a.diff(e) * chi**2 / (2 * a)).diff(e)) == 0
# Friedmann constraint = zero "Hamiltonian" of -3 M^2 a'^2 + red; it is conserved on shell.
ham = -3 * M**2 * a.diff(e)**2 + chi.diff(e)**2 / 2 + lam * chi**4 / 4
onshell = ham.diff(e).subs(a.diff(e, 2), 0).subs(chi.diff(e, 2), -lam * chi**3)
assert sp.simplify(onshell) == 0

# 4. T = K/sqrt(t): T^-2 is linear in t.
T = K / sp.sqrt(t)
assert sp.diff(T**-2, t, 2) == 0

# 5. W = int (-T_trace) a^3 dt per comoving volume, a = sqrt(t).
A = sp.sqrt(t)
def W(density):
    return sp.integrate(sp.simplify(density * A**3), (t, 0, t))
run, higgs, rest = W(D * T**4), W(nu**2 * T**2), W(m / A**3)
power = lambda f: sp.simplify(t * sp.diff(f, t) / f)
assert power(run) == sp.Rational(1, 2)    # like a, like eta
assert power(higgs) == sp.Rational(3, 2)  # like a^3
assert power(rest) == 1                   # conserved massive particles count t
assert power(W(4 * rv)) == sp.Rational(5, 2)   # vacuum term, not matter

# 6. Vacuum term nu^4/(lam_H T^4) against Fig. 3 (m_H = 125, v = 246 from memory, GeV).
lam_h, nu2 = sp.Rational(125**2, 2 * 246**2), sp.Rational(125**2, 2)
vac = [float(nu2**2 / (lam_h * T_**4)) for T_ in (160, 200, 300)]
assert [round(v_, 2) for v_ in vac] == [0.72, 0.30, 0.06]
rest_by_eye = [d - v_ for d, v_ in zip((0.70, 0.32, 0.11), vac)]   # figure readings, not exact
assert rest_by_eye[0] < 0 < rest_by_eye[1] < rest_by_eye[2] < 0.1

print("PASS R331")

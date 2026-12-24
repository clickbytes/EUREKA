"""R321: exact identities behind the claims, with negative controls. No cosmology is simulated."""
import mpmath as mp
import sympy as sp

t, k, c, V0, kap, w = sp.symbols('t k c V0 kappa w')
a = sp.Function('a')(t)
phi = sp.Function('phi')(t)
H = a.diff(t) / a

# F01: a^3 R/6 is a total derivative minus a^3 H^2 plus k a
assert sp.simplify(a**3 * (H.diff(t) + 2 * H**2 + k / a**2)
                   - ((a**3 * H).diff(t) - a**3 * H**2 + k * a)) == 0

# F01: sign of the residual constant for w <= 1/3 (T = -rho + 3p)
rho = sp.symbols('rho', positive=True)
Lam = kap * (-rho + 3 * w * rho) / 4
assert Lam.subs(w, 0) == -kap * rho / 4 and Lam.subs(w, sp.Rational(1, 3)) == 0

mp.mp.dps = 30
# closed dust history, k=1, a_max=1: dt = a da/y, y^2 = a(1-a)(u a^2+u a+1+u)
def y(x, u):
    return mp.sqrt(x * (1 - x) * (u * x**2 + u * x + 1 + u))

def gap(u):
    """int a^3 H^2 dt - k int a dt, half history; boundary term is zero."""
    return mp.quad(lambda x: y(x, u), [0, 1]) - mp.quad(lambda x: x**2 / y(x, u), [0, 1])

u = mp.findroot(gap, mp.mpf('0.9'))
assert abs(u - mp.mpf('0.9380036')) < 1e-6          # same root as R305 F05 and STO H3
# negative control: a history that breaks the closure condition breaks the identity
assert abs(gap(mp.mpf('0.3'))) > 0.05

# F01: stiff end a = t^(1/3): a^3 H -> 1/3, not zero, and a^3 H^2 ~ 1/t
tt = sp.symbols('tt', positive=True)
st = tt**sp.Rational(1, 3)
assert sp.simplify(st**3 * st.diff(tt) / st - sp.Rational(1, 3)) == 0
assert sp.simplify(st**3 * (st.diff(tt) / st)**2 * tt - sp.Rational(1, 9)) == 0

# negative control: an expanding sudden end (adot > 0, addot -> -infinity at t=1)
# has <R> = 0 with k < 0, so the end condition is needed
A = lambda x: x**(mp.mpf(2) / 3) - ((1 - x)**1.5 - 1) / 10
dA = lambda x: mp.mpf(2) / 3 * x**(-mp.mpf(1) / 3) + mp.mpf('0.15') * mp.sqrt(1 - x)
ddA = lambda x: -mp.mpf(2) / 9 * x**(-mp.mpf(4) / 3) - mp.mpf('0.075') / mp.sqrt(1 - x)
ksud = (mp.quad(lambda x: A(x) * dA(x)**2, [0, 1]) - A(1)**2 * dA(1)) / mp.quad(A, [0, 1])
assert ksud < 0 and dA(1) > 0 and ddA(1 - mp.mpf('1e-12')) < -1e4
assert abs(mp.quad(lambda x: A(x)**2 * ddA(x) + A(x) * dA(x)**2 + ksud * A(x), [0, 1])) < 1e-12

# F04: linear potential V = V0 - c phi
u_ = phi.diff(t)
eom = {phi.diff(t, 2): c - 3 * H * u_}
E = u_**2 / 2 + V0 - c * phi
assert sp.simplify(E.diff(t).subs(eom) + 3 * H * u_**2) == 0
assert sp.simplify((a**3 * u_).diff(t).subs(eom) - c * a**3) == 0
# F04: kinetic crunch, a ~ tau^(1/3), phidot ~ a^-3: a^3 phidot^2 ~ 1/tau (logarithm)
tau, ac, uc = sp.symbols('tau a_c u_c', positive=True)
aa = ac * tau**sp.Rational(1, 3)
assert sp.simplify(aa**3 * (uc * ac**3 / aa**3)**2 * tau - uc**2 * ac**3) == 0

# F04: trace identity R = -(phidot^2 - 4V + 3p - rho), V holding every constant
r_, p_, v_, V_, A_ = sp.symbols('rho p u V a', positive=True)
H2 = (r_ + v_**2 / 2 + V_ - 3 * k / A_**2) / 3
Hd = -(r_ + p_ + v_**2) / 2 + k / A_**2
assert sp.simplify(6 * (Hd + 2 * H2 + k / A_**2) + (v_**2 - 4 * V_ + 3 * p_ - r_)) == 0

print("u* =", mp.nstr(u, 8))
print("PASS R321")

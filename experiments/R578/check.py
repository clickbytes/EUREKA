"""Finite line-image controls and enclosed proper-time scales for R578."""
from fractions import Fraction as F
import sympy as sp

a, s, t, u, h, k = sp.symbols("a s t u h k", real=True, nonzero=True)
line = a+s*(t+u)
assert sp.integrate(line, (u, -h, h))/(2*h) == a+s*t
moment = sp.integrate(sp.exp(s*u/k), (u, -h, h))/(2*h)
assert sp.simplify(moment.rewrite(sp.exp) - (sp.sinh(s*h/k)/(s*h/k)).rewrite(sp.exp)) == 0
print("PASS BW1 centered finite arithmetic and positive-scale means")

# Take |s/k| h_small = log 2, h_large = 2 h_small.
assert sp.simplify(sp.sinh(2*sp.log(2))/(2*sp.sinh(sp.log(2)))-sp.Rational(5, 4)) == 0
for sign in (-1, 1):
    widths = [2, 1, 2, 1, 2] if sign == 1 else [1, 2, 1, 2, 1]
    assert all(sign * (2*h_i-3) * (-1)**i == 1 for i, h_i in enumerate(widths))
print("PASS BW2 strict 5/4 ratio of moment factors at either signed orientation")

z = sp.symbols("z", real=True)
assert sp.simplify(sp.diff(sp.log(sp.cosh(z)), z, 2)-1/sp.cosh(z)**2) == 0
assert sp.limit(sp.log(sp.sinh(z)/z)/z**2, z, 0) == sp.Rational(1, 6)
assert F(2, 100)+F(1, 100) < F(1, 25)
print("PASS BW3 centered curvature, uniform correction and combined comparison costs")

A, beta, omega, b, C, d = sp.symbols("A beta omega b C d", positive=True)
ell = A*(b-4*b*beta*omega*t-C*d**4)
assert ell.diff(t) == -4*A*b*beta*omega
assert sp.simplify(sp.log(1+ell).diff(t).subs(t, 0) -
                   ell.diff(t)/(1+ell.subs(t, 0))) == 0
H = F("67.4")/F("977.8e9")
tc = 2/(3*H)
N = 6*H**2*F(".315")*F(".0085")
r = F(4801, 2400)
yr = 31557600
# Machin identity via tan(4 atan(1/5)-atan(1/239)) = 1, angle in (0, pi/2).
assert sp.cancel((4*z*(1-z**2)/(1-6*z**2+z**4)).subs(z, sp.Rational(1, 5))) == sp.Rational(120,119)
assert (F(120,119)-F(1,239))/(1+F(120,119)/239) == 1
def arc(x, count):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(count))

p_lo = 16*arc(F(1,5), 10)-4*arc(F(1,239), 11)
p_hi = 16*arc(F(1,5), 11)-4*arc(F(1,239), 10)
assert 3 < p_lo < p_hi < 4
w_lo, w_hi = 1200*p_lo/tc, 1200*p_hi/tc
for L, floor_ns in [(5, 88), (20, 22500)]:
    lo, hi = L*w_lo, L*w_hi
    beta_lo, beta_hi = 1/(2*w_hi*tc), 1/(2*w_lo*tc)
    b_lo = (F(1,2)-hi**2/6)/(r**2/2-6*beta_lo**2-r**4*lo**2/6)
    b_hi = (F(1,2)-lo**2/6)/(r**2/2-6*beta_hi**2-r**4*hi**2/6)
    assert F(6,25) < b_lo < b_hi < F(13,50)
    A_lo = N/(2*w_hi**2*(1+r**2*b_hi))
    A_hi = N/(2*w_lo**2*(1+r**2*b_lo))
    assert 0 < A_lo < A_hi < F(1,1000)
    assert 512*beta_hi**3 < lo < hi < F(1,100)
    assert A_hi*beta_hi**2 < lo**2/500
    slope_lo, slope_hi = 2*A_lo*b_lo/tc, 2*A_hi*b_hi/tc
    err_lo, err_hi = A_lo*lo**4/100, A_hi*hi**4/100
    tau_lo, tau_hi = yr*err_lo/slope_hi, yr*err_hi/slope_lo
    assert tau_lo > F(floor_ns, 10**9)
    print(f"BW4 {2*L} proper years, slope/yr, level, seconds (rounded lower estimates)",
          *(f"{float(x):.9g}" for x in (slope_lo, err_lo, tau_lo)))
    assert tau_hi/tau_lo < 1+F(1,10**10)
print("PASS BW4 conditional proper-time comparator budgets with rational enclosures")

# A common slope-dependent shift leaves the second difference zero.
c, step = sp.symbols("c step", real=True)
assert sp.expand(sum(weight*(a+s*(t+i*step)+c) for i, weight in enumerate((1, -2, 1)))) == 0
print("PASS BW5 shared shape offset in an affine comparator")

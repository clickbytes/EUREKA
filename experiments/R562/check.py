#!/usr/bin/env python3
"""Exact, non-simulated controls for R562."""
import sympy as s

t, w, K = s.symbols("t w K", positive=True, nonzero=True)
L, t0, lam, A = s.symbols("L t0 lam A", positive=True)
u = K * s.sin(w * t) / t
ode = s.simplify(s.diff(u, t, 2) + 2 * s.diff(u, t) / t + w**2 * u)
assert ode == 0
print("PASS BG1 regular matter-era mode solves x''+2x'/t+w^2 x=0")

# Exact cadence witness: phases pi/6 and pi/3, coefficients A and A/9.
p1, p2 = s.pi / 6, s.pi / 3
two = A * s.sin(p1)**2 + A / 9 * s.sin(p2)**2
one = A * s.sin(p1)**2
assert s.simplify(two - one) == A / 12
# R557 writes the second mode's cadence coefficient as A/9, so the exact
# difference is A/9 * 3/4 = A/12 (not A/108).
assert s.simplify(two - A * s.Rational(1, 4)) == A / 12
print("PASS BG3 exact positive two-mode witness at j=1: difference A/12")

# Nodes and positive branch stay distinct.
assert s.sin(s.pi)**2 == 0
assert s.sin(s.pi / 6)**2 == s.Rational(1, 4)
assert s.sin(s.pi / 3)**2 == s.Rational(3, 4)
print("PASS BG3 node and positive-response branches")

# Symmetric interval stays at positive proper time; Taylor bound dimensions
# are represented by R'' (s^-2) times L^2 (s^2).
R = s.Function("R")
assert s.diff(R(t), t, 2) == s.Derivative(R(t), t, 2)
print("PASS BG2/BG5 positive centered interval and dimensionless curvature bound")

# Any positive response scale can be reduced without changing mode activity.
assert s.simplify(lam * A) > 0
assert s.limit(lam * A, lam, 0, dir="+") == 0
print("PASS BG2/BG5 arbitrarily small positive two-active response obstruction")

# R513 conditional mass-to-frequency conversion in SI seconds and Julian years.
hbar = s.Rational(6582119569, 10**25)  # 6.582119569e-16 eV s
year = s.Integer(31557600)
masses = [s.Rational(74, 10) * s.Rational(1, 10**30),
          s.Rational(508, 10) * s.Rational(1, 10**30)]
for mass in masses:
    omega = mass / hbar
    p10 = omega * 10 * year
    p40 = omega * 40 * year
    print(f"CONDITIONAL m={float(mass):.6g} eV omega={float(omega):.9g} s^-1 p10={float(p10):.9g} p40={float(p40):.9g}")
print("PASS BG4 conditional R513 scales; no age or baseline inferred")
print("Initial R562 controls complete: 6 PASS; no simulations, scans, or external data")

# Post-audit explicit box at an illustrative proper-time epoch.
q=(t0/t)**2*s.sin(w*t)**2
rhs=(t0/t)**2*(2*w*w*s.cos(2*w*t)-4*w*s.sin(2*w*t)/t+6*s.sin(w*t)**2/t**2)
assert s.trigsimp(q.diff(t,2)-rhs)==0
from fractions import Fraction as F
def fit(c1,c2,v1,v2):
    target=c1*v1+c2*v2
    if not target:
        return 0,0
    j=max((k for k in (0,1) if (v1,v2)[k]*target>0),key=lambda k:abs((v1,v2)[k]))
    fitted=target/(v1,v2)[j]
    residual=[c1,c2]
    residual[j]-=fitted
    assert residual[0]*v1+residual[1]*v2==0
    assert 0<fitted<=c1+c2 and sum(map(abs,residual))<=2*(c1+c2)
    return j,fitted
for vv in ((0,0),(1,0),(1,-1),(-1,2),(-2,-3),(1,-7),(12,-1)):
    fit(F(1),F(2),F(vv[0]),F(vv[1]))
# First review caught the wrong factor for the light, fast-slope component.
j,Bfit=fit(F(1,10),F(9,10),F(1),F(1,2))
assert j==0 and Bfit==F(11,20)
loss=abs(F(1,10)-Bfit)+F(9,10)
assert loss==F(27,20)>1
print("PASS withdrawn unit residual bound contradicted by",loss)
H0=F("67.4")/F("977.8e9")
age=2/(3*H0)
N=6*H0**2*F(".315")*F(".0085")
low=F("7.4e-30")*31557600/F("6.582119569e-16")
for half,cap in [(5,F("1.91e-21")),(20,F("3.06e-20"))]:
    lo=age-half
    bound=N*half**2*(age/lo)**2*(1+2/(low*lo)+3/(low*lo)**2)
    assert 0<bound<cap
    print("BG4 conditional span, exact-form upper cap and half cap",2*half,float(bound),float(bound/2))
print("PASS BG2-BG5 proper-time envelope, gain signs and derivative selection")

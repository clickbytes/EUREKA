#!/usr/bin/env python3
"""Exact weighted inverse, common-bias, R545 witness, and singular controls."""
import sympy as sp


def require(ok, label):
    if not ok:
        raise AssertionError(label)


pi = sp.pi
C = sp.Matrix([
    [1, 0, 0, 1/pi**2],
    [1, 0, 0, 1/(4*pi**2)],
    [1, 4/pi**2, 0, 0],
    [1, 8/pi**2, 16/pi**2, 8/pi**2],
])
require(C.det() == -48/pi**6, "R545 response invertible")
Ci = C.inv()
require(sp.simplify(Ci*C-sp.eye(4)) == sp.zeros(4), "exact inverse identity")
require(sp.simplify(Ci*sp.ones(4, 1)-sp.Matrix([1, 0, 0, 0])) == sp.zeros(4, 1),
        "common additive bias affects offset only")

Sigma = sp.diag(1, 4, 9, 16)
weighted = [sp.factor((Ci.row(k)*Sigma*Ci.row(k).T)[0]) for k in range(4)]
expected = [sp.Rational(65, 9), 73*pi**4/72, 749*pi**4/256, 80*pi**4/9]
require(weighted == expected, "exact inverse row weighted norms")

theta = sp.Matrix([7, 1, 0, sp.Rational(1, 2)])
Y = C*theta
rho = 1/(100*pi**2)
radii = [sp.simplify(rho*sp.sqrt(v)) for v in weighted]
require(all(sp.simplify(v < sp.Rational(1, 8)) is sp.true for v in radii[1:]),
        "all non-offset weighted radii below 1/8")
margin = sp.Rational(7, 8)*sp.Rational(3, 8)-sp.Rational(1, 8)**2
require(theta[1]*theta[3]-theta[2]**2 == sp.Rational(1, 2), "R545 witness rank two")
require(margin == sp.Rational(5, 16) and margin > 0, "robust rank-two separation")

# Sharp coordinate witnesses for the deterministic ellipsoid.
for k in range(4):
    r = Ci.row(k)
    norm2 = weighted[k]
    ew = rho*Sigma*r.T/sp.sqrt(norm2)
    require(sp.simplify((ew.T*Sigma.inv()*ew)[0]-rho**2) == 0,
            f"ellipsoid equality witness row {k}")
    require(sp.simplify((r*ew)[0]-rho*sp.sqrt(norm2)) == 0,
            f"sharp row bound row {k}")

Cs = C.copy()
Cs[1, :] = Cs[0, :]
require(Cs.det() == 0 and Cs.rank() == 3, "duplicated normalized gate is singular")
n = Cs.nullspace()[0]
require(Cs*n == sp.zeros(4, 1) and n != sp.zeros(4, 1), "singular coefficient obstruction")

print("R550 exact checks: PASS")
print("R550.1 weighted inverse row bounds and sharp ellipsoid witnesses PASS")
print("R550.2 normalized common additive bias cancellation PASS")
print("R550.3 R545 witness weighted radii and rank margin PASS")
print("R550.4 duplicated-gate singular obstruction PASS")
print("R550.5 scope: exact algebra only; no data, fit, or experimental claim")
print("weighted squared row norms:", *weighted)
print("rho:", rho)
print("weighted radii:", *radii)
print("rank margin:", margin)

# Post-review AU3, entrywise perturbations with exact zero in the offset column.
L = Ci[1:, :]
U = sp.ones(4,3)/(3000*pi**2)
feedback = sp.simplify(L.applyfunc(abs)*U)
sums = feedback*sp.ones(3,1)
require(sums == sp.Matrix([sp.Rational(1,1500),sp.Rational(13,8000),sp.Rational(1,375)]),
        "AU3 feedback row sums")
require(all(sp.simplify(t < sp.Rational(3,100)) for t in radii[1:]),"AU3 correlated budget")
q = max(sums)
bound = (sp.Rational(3,100)+q)/(1-q)
require(bound == sp.Rational(49,1496) and bound < sp.Rational(1,24),"AU3 weighted bound")
inv = (sp.eye(3)-feedback).inv()
require(all(x>=0 for x in inv), "AU3 nonnegative inverse")
radius = inv*(sp.ones(3,1)*sp.Rational(3,100)+feedback*sp.Matrix([1,0,sp.Rational(1,2)]))
require(all(0 <= r <= bound for r in radius), "AU3 exact simultaneous budget control")
print("PASS AU3 uncertain operator, shared offset and closed reading budget", bound)

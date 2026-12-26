#!/usr/bin/env python3
"""Exact local controls for R568; no scans or numerical fitting."""
import sympy as s

x = s.symbols('x', real=True)
c, b = s.symbols('c b', real=True)
P = x**3 + c*x + b
assert s.diff(P, x, 3) == 6
assert s.diff(P, x, 2) == 6*x
assert s.diff(P, x, 1) == 3*x**2 + c
print("PASS BM1 normalized cubic; b and c vanish from third derivative")

# Four distinct ordered rows: barycentric weights annihilate 1,x and return 1
# on the monic cubic. This is the exact four-row contrast, for every c,b.
z = s.symbols('z0:4', real=True)
w = [1 / s.prod(z[i] - z[j] for j in range(4) if j != i) for i in range(4)]
for k in range(4):
    assert s.factor(sum(w[i] * z[i]**k for i in range(4)) - (1 if k == 3 else 0)) == 0
print("PASS BM2 signed divided difference: constants/linear terms cancel, cubic contrast is 1")

# Exact comparison on [-2,2].
def weight_norm(nodes):
    return s.simplify(sum(s.Rational(1, 1) / abs(s.prod(nodes[i]-nodes[j] for j in range(4) if j != i)) for i in range(4)))
sym = [-2, -1, 1, 2]
even = [-2, s.Rational(-2,3), s.Rational(2,3), 2]
assert weight_norm(sym) == s.Rational(1, 2)
assert weight_norm(even) == s.Rational(9, 16)
print("PASS BM2 symmetric vs evenly spaced contrast norms:", weight_norm(sym), weight_norm(even))

# Only a universal amplitude lower bound follows; no equioscillation claim.
assert 1 / weight_norm(sym) == 2
print("PASS BM2 universal row-amplitude bound; no equioscillation asserted")

# x=d*u: cubic contrast scales d^3 and a readout width d/20 maps to 1/20.
d, u = s.symbols('d u', positive=True, real=True)
assert s.expand((d*u)**3 + c*d*u + b).coeff(u, 3) == d**3
assert s.simplify((d/s.Integer(20))/d) == s.Rational(1,20)
print("PASS BM3/BM5 scale: cubic contrast d^3; calibrated support width d/20 -> 1/20")

# The symmetric contrast explicitly cancels b,c for all real values.
vals = [s.expand(P.subs(x, q)) for q in sym]
weights = [s.Rational(-1,12), s.Rational(1,6), s.Rational(-1,6), s.Rational(1,12)]
assert s.simplify(sum(a*v for a,v in zip(weights, vals))) == 1
print("PASS BM4 exact control: symmetric four-reading contrast survives floating baseline and linear drift")
print("R568 complete: 5 frozen targets covered; symbolic controls only")

# Post-review exact global optimization and equal-spacing control.
r=s.symbols('r',positive=True)
outer=8-6*r**2+2*r**3
middle=4*r**3
assert s.expand(outer-middle-2*(1-r)*(r+2)**2)==0
assert s.expand(outer.diff(r)-6*r*(r-2))==0
assert outer.subs(r,1)==middle.subs(r,1)==4
for centers,lin,gap in [([-2,-1,1,2],-3,4),
      ([-2,-s.Rational(2,3),s.Rational(2,3),2],-s.Rational(28,9),s.Rational(32,9))]:
    v=[s.expand(u**3+lin*u) for u in centers]
    assert [v[j+1]-v[j] for j in range(3)]==[gap,-gap,gap]
assert s.Rational(4)/(s.Rational(32,9))==s.Rational(9,8)
g=lambda u:u**3-3*u
assert g(s.Rational(39,20))>s.Rational(3,2)
assert max(g(s.Rational(19,20)),g(s.Rational(21,20)))<-s.Rational(3,2)
print("PASS corrected maximum gap 4 and equal-spacing optimum 32/9, edge controls")

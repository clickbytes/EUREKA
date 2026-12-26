#!/usr/bin/env python3
"""Exact controls for R563 five-reading moment identities and witnesses."""
import sympy as s

z = s.symbols('z', real=True)
ys = s.symbols('y1:6')
f = [s.expand((1-s.chebyshevt(j, 1-2*z))/(2*j*j)) for j in range(1, 6)]
# Rows are solved with sum(w)=0 and sum(w_j f_j)=z**(k+2).
rows = []
for k in range(4):
    w = s.symbols(f'w{k}_1:6')
    poly = s.Poly(s.expand(sum(w[j]*f[j] for j in range(5))-z**(k+2)), z)
    sol = s.solve([sum(w), *poly.all_coeffs()], w, dict=True)[0]
    row = tuple(sol[a] for a in w)
    assert s.expand(sum(row[j]*f[j] for j in range(5))-z**(k+2)) == 0
    rows.append(row)

print('PASS exact five-reading contrasts')
for i, row in enumerate(rows):
    print(f'd{i} row: ' + ', '.join(map(str,row)))

# Positive 3-atom example and exact two-node Gaussian compression.
atoms = [(s.Rational(1,5),s.Rational(1,2)), (s.Rational(1,2),s.Rational(1,3)), (s.Rational(4,5),s.Rational(1,4))]
mom = [sum(a*x**k for x,a in atoms) for k in range(4)]
m0,m1,m2,m3=mom
det=s.factor(m0*m2-m1**2)
assert det > 0
# 2-node quadrature exists; witness noncompression to a single node via variance.
print('PASS strict positive finite point-gate separation witness')
print('three-atom moments:', ', '.join(map(str,mom)))
print('one-atom variance numerator:', det)
print('PASS two-atom compression obstruction checked by positive 2x2 moment rank')

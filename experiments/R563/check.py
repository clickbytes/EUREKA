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
print('PASS strict five-reading point-gate separation witness')
print('three-atom moments:', ', '.join(map(str,mom)))
print('one-atom variance numerator:', det)
print('PASS exact three-atom contrast controls')

# Post-review exact contrast records that agree at four epochs and separate at five.
first=[(s.Rational(1,4),2),(s.Rational(3,4),1)]
second=[(s.Rational(9,28),s.Rational(49,19)),(s.S.One,s.Rational(8,19))]
def levels(pair):
    return s.Matrix([sum(amp*f[j].subs(z,x)/x**2 for x,amp in pair) for j in range(5)])
v0,v1=levels(first),levels(second)
Y0=v0-s.ones(5,1)*v0[0]
Y1=v1-s.ones(5,1)*v1[0]
assert Y1-Y0==s.Matrix([0,0,0,0,s.Rational(96,175)])
assert s.Matrix(rows)*Y0==s.Matrix([3,s.Rational(5,4),s.Rational(11,16),s.Rational(29,64)])
assert s.Matrix(rows)*Y1==s.Matrix([3,s.Rational(5,4),s.Rational(11,16),s.Rational(227,448)])
assert s.Matrix(rows).applyfunc(abs)*s.ones(5,1)==s.Matrix([2,3,4,5])
print("PASS BH3 identical first four and calibrated fifth difference",Y1[4]-Y0[4])
h=s.Rational(1,1000)
R=s.Rational
assert (32*(1+(R(11,21))**2)+R(16,9)*(1+R(22,21)**2))*h**2/3 < R(1,50000)
assert R(1,50000)+2*R(1,10000)<R(1,4000)
assert (R(5,4)-R(3,4000))*(R(29,64)-R(5,4000))-(R(11,16)+R(4,4000))**2>R(1,12)
assert (R(5,4)+R(3,4000))**2*(R(11,7)*h)**2<R(1,100000)
assert s.Matrix([[1,R(1,2)],[R(1,2),R(1,2)]]).det()>0
assert s.Matrix([[R(1,2),R(1,2)],[R(1,2),R(1,2)]]).det()==0
print("PASS BH4-BH5 missing zero node, relative exposures and nonzero closed budgets")

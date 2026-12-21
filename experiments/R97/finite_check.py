import sympy as s
from fractions import Fraction as Q
A=[(Q(11,16),Q(1,2)),(Q(13,16),Q(1,2))]
B=[(Q(5,8),Q(1,8)),(Q(3,4),Q(3,4)),(Q(7,8),Q(1,8))]
mom=lambda d,j:sum(w*x**j for x,w in d)
K=lambda d,b:sum(w*(x-b)*abs(x-b) for x,w in d)
assert all(mom(A,j)==mom(B,j) for j in range(3))
for b in [Q(-1,2),Q(0),Q(1,2)]:assert K(A,b)==K(B,b)
assert K(A,Q(13,16))==-Q(1,128) and K(B,Q(13,16))==-Q(7,1024)
nodes=[-s.Integer(1),-s.Rational(1,3),s.Rational(1,3),s.Integer(1)]
probes=[-s.Rational(3,4),-s.Rational(1,4),s.Rational(1,4),s.Rational(3,4)]
M=s.Matrix([[(x-b)*abs(x-b) for x in nodes] for b in probes])
assert M.det()!=0
w=s.Matrix([s.Rational(1,10),s.Rational(2,10),s.Rational(3,10),s.Rational(4,10)])
assert M.inv()*(M*w)==w
print('PASS arbitrary finite-probe null example; added contrast 1/1024; restricted known-node determinant',M.det())

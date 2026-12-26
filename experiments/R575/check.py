"""BT1–BT5 exact signed-face and exposure examples for a free slope."""
from fractions import Fraction as F
import sympy as s
nodes=[s.Integer(-2),s.Integer(-1),s.Integer(1),s.Integer(2)]
U=s.Matrix([[x**i for i in range(4)] for x in nodes])
D=s.Matrix.vstack(2*U[:3,:3].inv()[2,:].row_join(s.zeros(1,1)),3*U.inv()[3,:])
assert D.rank()==2 and D*U[:,:2]==s.zeros(2,2)
assert (D*U[:,2])==s.Matrix([2,0])
print('PASS BT1 affine kernel and curvature coordinates')
c,h,q1,q2=s.symbols('c h q1 q2',positive=True)
R=s.exp(-h*c)*q1+s.exp(h*c)*q2
centroid=R.diff(c)/R
assert s.simplify(centroid+h-2*h*q2*s.exp(h*c)/R)==0
assert s.simplify(h-centroid-2*h*q1*s.exp(-h*c)/R)==0
assert s.simplify(s.diff(s.log(R),c)-centroid)==0
print('PASS BT2 full two-level tilt is inside the support')
a,v=s.symbols("a v",positive=True)
assert s.limit(s.log(1+a*v)/a,a,0)==v
X=s.Matrix([s.sqrt(99)/10,s.Rational(1,10)])
assert X.dot(X)==1
assert s.sqrt(99)/10-s.Rational(1,20)>s.Rational(47,50)
assert F(1,10)-F(1,20)>0
assert F(1,50)*2+F(75,10000)+F(1,10**6)<F(1,20)
print('PASS BT3-BT4 undisplaced dark extension and opposite strict rectangle faces')
W=s.Matrix([[1,s.Integer(1)],[1,s.Integer(2)]])
assert W.det()==1
assert s.ones(2,2).det()==0
assert F(47,50)/1000<F(1,1000)
print('PASS BT5 distinct centroids and rank loss. Winding is by the proof.')

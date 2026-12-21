"""Exact two-frame and common-channel controls."""
import sympy as s
N=s.Matrix([[-1,1,0],[-1,-1,1]])
assert N.rank()==2 and N*s.Matrix([1,1,2])==s.zeros(2,1)
assert N.col_join(s.Matrix([[1,0,0]])).rank()==3
B=s.Matrix([[5,3],[3,5]])/4
d=s.Matrix([1,0])
J=s.diag(1,-1)
assert B.T*J*B==J
v=B*d-d
q,h=s.symbols('q h')
assert -B*d*q+h*v+q*d==(h-q)*v
assert s.eye(2)*d-d==s.zeros(2,1)
bad=N*s.Matrix([0,1,0])
good=N*s.Matrix([0,1,2])
H=v.col_join(v)
l=s.Matrix([0,1,0,-1])
required=s.kronecker_product(bad,v)
assert all(abs(x)<=b for x,b in zip(required,H))
assert l.dot(H)==0 and l.dot(required)==s.Rational(3,2)
assert s.kronecker_product(good,v)==H
assert (v.T*J*v)[0]<0
# Signed slab corrections cancel the added side and source integrals.
si,sf,ui,uf=s.symbols('si sf ui uf')
assert s.expand((uf-sf)-(ui-si)+(sf-si)-(uf-ui))==0
print("PASS boost, wedge signs, nullspace, anchor, compatible and separated joint defects")

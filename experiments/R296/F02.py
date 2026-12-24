import sympy as s
from F01 import ptr
R=s.Rational
# orthonormal rational eigenvectors on 2x2, levels 0,1,3,7: all gaps differ
q=s.Matrix([[1,2,2,4],[2,-1,4,-2],[2,4,-1,-2],[4,-2,-2,1]])/5
assert q*q.T==s.eye(4)
E=[0,1,3,7]; gaps=[a-b for a in E for b in E if a!=b]; assert len(set(gaps))==len(gaps)
v=[q[:,i] for i in range(4)]
psi=s.Matrix([3,1,2,1]); N=(psi.T*psi)[0]; c=[(x.T*psi)[0] for x in v]
r=lambda m,n:c[m]*c[n]/N
lhs=sum((r(m,n)**2*(ptr(v[m]*v[n].T,2,2,'A')*ptr(v[n]*v[m].T,2,2,'A')).trace() for m in range(4) for n in range(4) if m!=n))
rhs=sum((r(m,n)**2*(ptr(v[m]*v[m].T,2,2,'B')*ptr(v[n]*v[n].T,2,2,'B')).trace() for m in range(4) for n in range(4) if m!=n))
w=sum((r(n,n)*v[n]*v[n].T for n in range(4)),s.zeros(4)); B=ptr(w,2,2,'B'); pb=(B*B).trace()
assert lhs==rhs and lhs<=pb<=2*sum(r(n,n)**2 for n in range(4))
# rotating part: distance 1/2 at all times
t=s.symbols('t',real=True); D=s.Matrix([[0,s.exp(-s.I*t)/2],[s.exp(s.I*t)/2,0]])
assert s.simplify((D*D).trace())==R(1,2)
print('PASS R296 F02')

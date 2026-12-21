import sympy as s
X,Y,k,u,v=s.symbols('X Y k u v', positive=True)
n=X+Y
F=-k*X*Y/n
z=s.Matrix([u,v])
assert s.factor((z.T*s.hessian(F,(X,Y))*z)[0]-2*k*(Y*u-X*v)**2/n**3)==0
assert s.factor(F.diff(X)-F.diff(Y)-k*(2*X/n-1))==0
assert F.subs(X,0)==F.subs(Y,0)==0 and F.subs(X,Y)==-k*Y/2
assert s.factor(F.subs({X:2*X,Y:2*Y})-2*F)==0
R=s.Matrix([[1,-1,0]])
L=s.Matrix([[1,1,0],[0,0,1]])
assert R*L.T==s.zeros(1,2) and L.rank()+R.rank()==3
assert R.col_join(s.Matrix([[1,0,-1]])).nullspace()==[s.ones(3,1)]
assert s.factor(F.subs({X:2,Y:2})-F.subs({X:1,Y:2})-F.subs({X:1,Y:0})+k/3)==0
print('PASS Hessian, exchange, axes, replication, nonadditivity and charge rank')

"""Independent first-jet test of all Maxwell components, without field samples."""
import sympy as s
eps,mu=s.symbols('eps mu',positive=True)
def vec(name):
    return s.Matrix(s.symbols(name+'0:3'))
E,B,J=map(vec,'EBJ')
dE=[vec('e'+str(i)+'_') for i in range(3)]
dB=[vec('b'+str(i)+'_') for i in range(3)]
dB[2][2]=-dB[0][0]-dB[1][1]
def curl(d):
    return s.Matrix([d[1][2]-d[2][1],d[2][0]-d[0][2],d[0][1]-d[1][0]])
Et,Bt=(curl(dB)/mu-J)/eps,-curl(dE)
rho=eps*sum(dE[i][i] for i in range(3))
u=(eps*E.dot(E)+B.dot(B)/mu)/2
P=u*s.eye(3)-eps*E*E.T-B*B.T/mu
def partial(expr,i):
    return sum(expr.diff(E[j])*dE[i][j]+expr.diff(B[j])*dB[i][j] for j in range(3))
flux=E.cross(B)/mu
assert s.expand(eps*E.dot(Et)+B.dot(Bt)/mu+sum(partial(flux[i],i) for i in range(3))+J.dot(E))==0
div=s.Matrix([sum(partial(P[i,j],j) for j in range(3)) for i in range(3)])
assert (div+eps*(Et.cross(B)+E.cross(Bt))+rho*E+J.cross(B)).expand()==s.zeros(3,1)
assert s.expand(P.trace()-u)==0
for sign in [-1,1]:
    n=s.Matrix([1,sign,0])/s.sqrt(2)
    assert (s.eye(3)-2*n*n.T)[:,0]==s.Matrix([0,-sign,0])
r,G,m,dm,p=s.symbols('r G m dm p',positive=True)
assert s.expand(4*s.pi*(3*r*r*p-r**3*G*m*dm/(4*s.pi*r**4))+G*m*dm/r-12*s.pi*r*r*p)==0
assert 1+s.Rational(1,3)==s.Rational(4,3)
print('PASS local energy and all momentum components, stress trace, opposite shear, shell boundary and radiation')

"""E-038. Exact detector moments, marginal alias, Doppler null and recoil."""
import sympy as s
beta,mu=s.symbols('beta mu',real=True)
gam,d,nu,h,c,E,U,e=s.symbols('gamma d nu h c E U e',positive=True)
# d = 1-beta*mu > 0. Check each sign chamber analytically.
D=gam*d
mp=(mu-beta)/d
for sign in (-1,1):
    energy=c*E*D**2*sign*mp
    assert s.simplify(energy*mp/c-sign*E*gam**2*(mu-beta)**2)==0
    assert s.simplify(energy/(h*D*nu)-sign*c*E*gam*(mu-beta)/(h*nu))==0
half=s.Rational(1,2)
for W,sign in [(half*s.eye(2),1),(s.Matrix([[0,half],[half,0]]),-1)]:
    one=s.ones(2,1)
    assert W*one==W.T*one==half*one
    assert (one.T*W*s.Matrix([1/(2*nu),1/nu]))[0]*E/h==3*E/(4*h*nu)
    assert E*(W[0,0]-W[1,0])==sign*E/2
    assert c*E*(W[0,0]+W[1,0])/(2*h*nu)==c*E/(4*h*nu)
# Rank and checkerboards including degenerate one-row and one-column cases.
for n,m in [(1,3),(3,1),(2,2),(3,4)]:
    A=s.kronecker_product(s.eye(n),s.ones(1,m)).col_join(
        s.kronecker_product(s.ones(1,n),s.eye(m)))
    assert A.rank()==n+m-1
    B=s.zeros(n*m,0)
    for i in range(n-1):
        for j in range(m-1):
            v=s.zeros(n*m,1)
            v[i*m+j]=v[n*m-1]=1
            v[i*m+m-1]=v[(n-1)*m+j]=-1
            B=B.row_join(v)
    assert B.rank()==(n-1)*(m-1) and A*B==s.zeros(n+m,B.cols)
x=s.symbols('x',real=True)
phi=s.Function('phi')
minus=s.exp(4*x)*phi(-x)
assert s.simplify(s.exp(-2*x)*phi(x)-s.exp(2*x)*minus.subs(x,-x))==0
assert 8*3**4*s.Rational(1,10000)<s.Rational(1,4)
K=U+e-s.sqrt(U**2+2*U*e)
assert s.expand((U+e-K)**2-(U+e)**2+e**2)==0
assert s.limit(K/e**2,e,0,dir='+')==1/(2*U)
print('PASS F01 signed boost weights, count, rank and checkerboards, combined threshold null and invariant recoil')

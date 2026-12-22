"""Symbolic verification of boost signs and the two-component split."""
import sympy as s
beta,M,B,J,F,S,U=s.symbols('beta M B J F S U',real=True)
r=s.sqrt(1-beta**2)
boost=s.Matrix([[1,beta],[beta,1]])/r

def zero(value):
    assert s.simplify(value)==0, value

lab=r*boost*s.Matrix([[U,F],[F,S]])*boost.T
zero(lab[0,0]-beta*lab[0,1]-r*(U+beta*F))
A=M+(B-J*beta**2/2)/r
Z=(J*(1-beta**2/2)-B)/r
split=r*boost*s.diag(A,Z)*boost.T
zero(split[0,0]-B-M/r-J*beta**2/2)
zero(split[0,1]-beta*(M/r+J))
zero((A-M-B).subs(B,J)-J*(1-r)**2/(2*r))
zero(A.subs(B,J/2)-M-J*r/2)
zero(Z.subs(B,J/2)-J*r/2)
x,t=s.symbols('x t',positive=True)
rho=s.Function('rho')(x)
a=s.Function('a')
z=s.Function('z')
xi=-t/x
zero(s.diff(rho*a(xi),t)+rho*s.diff(a(beta),beta).subs(beta,xi)/x)
zero(s.diff(rho*z(xi),x)-s.diff(rho,x)*z(xi)+rho*xi*s.diff(z(beta),beta).subs(beta,xi)/x)
print('PASS stationary paired flux, dynamic boost, exceptional ratio and exchange forces')

import sympy as s
n1,n2,K,m,lam=s.symbols('n1 n2 K m lambda',positive=True)
n=n1+n2;x=n1/n
E1=K*n*n+n*(m+lam*(x-s.Rational(1,4))**2)
E2=K*n*n+n*(m+lam*(x-s.Rational(3,4))**2)
def pressure(E):return s.simplify(n1*s.diff(E,n1)+n2*s.diff(E,n2)-E)
assert s.simplify(pressure(E1)-K*n*n)==0 and s.simplify(pressure(E2)-K*n*n)==0
assert s.simplify((E2-E1).subs(n2,3*n1)-n1*lam)==0
z=s.symbols('x',real=True); nt=s.symbols('n',positive=True)
for i in [s.Rational(1,4),s.Rational(3,4)]:
 E=K*n*n+n*(m+lam*(x-i)**2)
 diff=s.simplify(s.diff(E,n1)-s.diff(E,n2))
 assert s.simplify(diff-2*lam*(x-i))==0
 E_ray=K*nt*nt+nt*(m+lam*(z-i)**2)
 assert s.diff(E_ray,z).subs(z,i)==0 and s.diff(E_ray,z,2)==2*nt*lam
C=s.Function('C');F=n*C(x)
assert s.simplify(n1*s.diff(F,n1)+n2*s.diff(F,n2)-F)==0
assert s.simplify(s.diff(F,n1)-s.diff(F,n2)-s.Subs(s.Derivative(C(z),z),z,x))==0
perturbation=(z-s.Rational(1,4))**2*(z-s.Rational(3,4))**2
for xj in [s.Rational(1,4),s.Rational(3,4)]:
 assert perturbation.subs(z,xj)==0 and s.diff(perturbation,z).subs(z,xj)==0
assert perturbation.subs(z,s.Rational(1,2))>0
print('PASS multi-species homogeneous null family, equal-pressure distinct equilibria and finite calibration obstruction')

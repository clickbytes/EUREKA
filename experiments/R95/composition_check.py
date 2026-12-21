import sympy as s
T,x,n1,n2,n,K=s.symbols('T x n1 n2 n K',positive=True)
C=s.Function('C')(T,x)
F=n*C
assert s.simplify(n*s.diff(F,n)-F)==0
assert s.simplify(-s.diff(F,T)+n*s.diff(C,T))==0
assert s.simplify(F-T*s.diff(F,T)-n*(C-T*s.diff(C,T)))==0
nt=n1+n2; xx=n1/nt
Fm=nt*C.subs(x,xx)
assert s.simplify(s.diff(Fm,n1)-s.diff(Fm,n2)-s.diff(C,x).subs(x,xx))==0
T1,T2,x1,x2=s.symbols('T1 T2 x1 x2',real=True)
def loop(A,B):
 return s.simplify(s.integrate(A.subs(x,x1),(T,T1,T2))+s.integrate(B.subs(T,T2),(x,x1,x2))-s.integrate(A.subs(x,x2),(T,T1,T2))-s.integrate(B.subs(T,T1),(x,x1,x2)))
assert s.simplify(loop(x,s.Integer(0))+(T2-T1)*(x2-x1))==0
assert loop(x,T)==0
perturb=(T-1)**2*(T-2)**2*(x-s.Rational(1,4))**2*(x-s.Rational(3,4))**2
for Tj in [1,2]:
 for xj in [s.Rational(1,4),s.Rational(3,4)]:
  for f in [perturb,s.diff(perturb,T),s.diff(perturb,x)]: assert f.subs({T:Tj,x:xj})==0
assert perturb.subs({T:s.Rational(3,2),x:s.Rational(1,2)})!=0
print('PASS warm composition pressure-null potential, calibrated finite loop and hidden between-sample perturbation')

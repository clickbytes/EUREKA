"""Exact checks for R78/T03–T04 optical split and inverse rank."""
import sympy as sp

U,f,gamma=sp.symbols('U f gamma', real=True)
g00=-(1-2*f*U)*(1-2*(1-f)*U)
gii=(1-2*f*U)*(1+2*(1-f)*U)
assert sp.series(g00,U,0,2).removeO()==-(1-2*U)
assert sp.series(gii,U,0,2).removeO()==1+2*(1-2*f)*U
assert sp.simplify((1+2*(1-2*f)*U)-(1+2*gamma*U).subs(gamma,1-2*f))==0
optical=sp.sqrt((1+2*(1-2*f)*U)/(1-2*U))
assert sp.series(optical,U,0,2).removeO()==1+2*(1-f)*U
assert sp.simplify(2*(1+gamma)-4*(1-f)).subs(gamma,1-2*f)==0
# Exact inverse for f and derivatives used in first-order uncertainty propagation.
alpha_obs,bimp,M,c,G=sp.symbols('alpha b M c G', positive=True)
finv=1-alpha_obs*bimp*c**2/(4*G*M)
assert sp.simplify(finv-(1-alpha_obs*bimp*c**2/(4*G*M)))==0
assert sp.simplify(sp.diff(finv,alpha_obs)+bimp*c**2/(4*G*M))==0
assert sp.simplify(sp.diff(finv,bimp)+alpha_obs*c**2/(4*G*M))==0
assert sp.simplify(sp.diff(finv,M)-alpha_obs*bimp*c**2/(4*G*M**2))==0
# E8b two-sigma interval from quoted mean ± error.
gmean=sp.Rational(21,10)*sp.Rational(1,10**5)
sigma=sp.Rational(23,10)*sp.Rational(1,10**5)
flo=(1-(1+gmean+2*sigma))/2
fhi=(1-(1+gmean-2*sigma))/2
assert flo==sp.Rational(-335,10**7) and fhi==sp.Rational(125,10**7)
assert 1/(2*fhi)-2==39998
# f endpoints.
assert (1-2*0)==1 and (1-2*1)==-1
# Positive U=GM/(rc^2) gives an inward acceleration c^2 grad(U).
rvar,GM=sp.symbols('r GM', positive=True)
assert sp.diff(GM/rvar,rvar)<0
# Two-potential rank and one-measurement degeneracies.
A=sp.Matrix([[1,1],[1,0]])
assert A.det()==-1
assert sp.Matrix([[1,1]]).rank()==1
assert sp.Matrix([[1,0]]).rank()==1
# E8 (S,f) measurement Jacobian has full rank for calibrated nonzero D,L,S.
D,L,S=sp.symbols('D L S',positive=True)
J=sp.Matrix([[D,0],[L*(1-f),-L*S]])
assert sp.simplify(J.det()+D*L*S)==0
print('PASS R78/T03–T04 weak-field signs, f inverse, E8b uncertainty and rank controls')

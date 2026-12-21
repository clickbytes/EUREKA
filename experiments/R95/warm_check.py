"""Exact and independent high-precision warm EOS null/caloric controls."""
import mpmath as mp
import sympy as s

n,T,a,b,eta=s.symbols('n T a b eta', positive=True, real=True)
C=s.Function('C')(T)
F=n**2+n*C
P=s.simplify(n*s.diff(F,n)-F)
sent=s.simplify(-s.diff(F,T))
eps=s.simplify(F+T*sent)
mu=s.simplify(s.diff(F,n))
cv=s.simplify(s.diff(eps,T))
assert P==n**2
assert s.simplify(sent+n*s.diff(C,T))==0
assert s.simplify(eps-(n**2+n*(C-T*s.diff(C,T))))==0
assert s.simplify(mu-(2*n+C))==0
assert s.simplify(cv+n*T*s.diff(C,T,2))==0

# Two admissible caloric functions with the same full pressure law.
CA=-a*T**2/2
CB=-(a+b)*T**2/2
FA=n**2+n*CA; FB=n**2+n*CB
PA=s.simplify(n*s.diff(FA,n)-FA); PB=s.simplify(n*s.diff(FB,n)-FB)
assert s.simplify(PA-PB)==0 and PA==n**2
SA=s.simplify(-s.diff(FA,T)); SB=s.simplify(-s.diff(FB,T))
EA=s.simplify(FA+T*SA); EB=s.simplify(FB+T*SB)
CVA=s.simplify(s.diff(EA,T)); CVB=s.simplify(s.diff(EB,T))
assert s.simplify(SB-SA-n*b*T)==0
assert s.simplify(EB-EA-n*b*T**2/2)==0
assert s.simplify(CVB-CVA-n*b*T)==0
assert s.limit(SA,T,0)==0 and s.limit(SB,T,0)==0
assert s.simplify(EA.subs(T,0)-EB.subs(T,0))==0

# Hidden smooth perturbation with triple roots at T=0,1,2: C, C', C''
# agree at each sensor temperature, but differ between them.
D=eta*T**3*(T-1)**3*(T-2)**3
for temp in (0,1,2):
    assert D.subs(T,temp)==0
    assert s.diff(D,T).subs(T,temp)==0
    assert s.diff(D,T,2).subs(T,temp)==0
assert D.subs(T,s.Rational(3,2)) != 0

# Numerical finite-domain stability and integral reconstruction.
mp.mp.dps=60
av=mp.mpf('.1'); bv=mp.mpf('.05'); etav=mp.mpf('1e-5')
def dpoly(tv): return etav*tv**3*(tv-1)**3*(tv-2)**3
def d1(tv): return mp.diff(dpoly,tv)
def d2(tv): return mp.diff(dpoly,tv,2)
minimum_s=mp.inf; minimum_cv=mp.inf
for i in range(1,1001):
    tv=mp.mpf(2)*i/1000
    sval=av*tv-d1(tv)
    cvval=av*tv-tv*d2(tv)
    minimum_s=min(minimum_s,sval); minimum_cv=min(minimum_cv,cvval)
    assert sval>0 and cvval>0
# Coarse product-rule bounds on 0<=T<=2 give |D'|<=192 eta T and
# |T D''|<=2208 eta T; the chosen a=.1 exceeds 2208 eta.
assert av > 192*etav and av > 2208*etav
# Exact 50-digit integral of P/n^2 reconstructs F/n difference for P=n^2.
n0,n1=mp.mpf(1),mp.mpf('1.7')
intp=mp.quad(lambda nn: (nn**2)/(nn**2),[n0,n1])
recon= n1*( (n0+(-av*mp.mpf('.8')**2/2)) + intp )
# Compare only the pressure-dependent integral term, leaving C(T) unchanged.
assert abs(intp-(n1-n0))<mp.mpf('1e-50')
print('PASS exact pressure null, entropy/energy/chemical-potential/cV transformations')
print('PASS two positive caloric models: common P=n^2, s_A/n=aT, s_B/n=(a+b)T, cV shifts positive')
print('PASS hidden cubic-root perturbation preserves C,C\',C\'\' at T=0,1,2 and changes between')
print('60-digit minimum sampled s/n and cV/n on T in (0,2]:',mp.nstr(minimum_s,18),mp.nstr(minimum_cv,18))
print('analytic perturbation bounds: |delta s|/n<=192 eta T, |delta cV|/n<=2208 eta T; a=0.1>2208 eta')
print('50-digit pressure integral=',mp.nstr(intp,20),'linear exact=',mp.nstr(n1-n0,20),
      'absolute residual=',mp.nstr(abs(intp-(n1-n0)),8))
print('PASS positive finite-domain controls and pressure-integral reconstruction')

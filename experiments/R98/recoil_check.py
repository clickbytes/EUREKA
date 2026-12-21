import sympy as s
import mpmath as mp
M,c,e,u=s.symbols('M c e u',positive=True)
rest=s.sqrt(M*M*c**4+2*M*c*c*e)
assert s.simplify(rest**2-((M*c*c+e)**2-e**2))==0
series=s.series(s.sqrt(1+2*u)-1,u,0,4).removeO()
assert s.simplify(series-(u-u*u/2+u**3/2))==0
K=M*c*c+e-rest
assert s.simplify(s.diff(K,e,2)-M**2*c**4/rest**3)==0
# Exact opposite / collinear total four-momentum controls.
assert s.simplify(s.sqrt((M*c*c+2*e)**2)-(M*c*c+2*e))==0
assert s.simplify((M*c*c+2*e)**2-(2*e)**2-(M*M*c**4+4*M*c*c*e))==0
mp.mp.dps=50
k=lambda en:10+en-mp.sqrt(100+20*en)
assert 0<2*k(1)<k(2)
print('PASS invariant mass and expansion; reset convexity; isolated total four-momentum invariance')
print('50-digit recoil one, two collinear, fixed-mass reset pair',*[mp.nstr(x,20) for x in [k(1),k(2),2*k(1)]])

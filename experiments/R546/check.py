"""Finite response, a biased two-axis inverse and a three-point ambiguity."""
import sympy as sp

x,C,u,b,t = sp.symbols("x C u b t", real=True)
s = C*x**2/2
g = sp.diff(sp.log(1+s),x)
P = 2*C*(sp.exp(-u)-sp.exp(-2*u))
assert sp.cancel(g**2-P.subs(u,sp.log(1+s)))==0
assert sp.cancel((1+s)**2*g**2-2*C*s)==0
assert sp.cancel(P.diff(u).subs(u,sp.log(1+s))-2*C*(1-s)/(1+s)**2)==0
assert sp.simplify(P.diff(u,2)-2*C*(sp.exp(-u)-4*sp.exp(-2*u)))==0
print("PASS AQ1-AQ2 fractional force, inverse transformation and curvature")
h = sp.Rational(1,100)
secant = h/(1+h)**2/sp.log(1+h)
local = (1-h)/(1+h)**2
print("AQ3 log shift, secant C_app/C, local C_app/C",*(sp.N(v,15) for v in (sp.log(1+h),secant,local)))
assert local==sp.Rational(9900,10201)
j = sp.symbols("j")
assert sp.limit(j/(1+j)**2/sp.log(1+j),j,0)==1
alpha,beta = 2*C*b,-2*C*b**2
assert sp.cancel(-alpha**2/(2*beta)-C)==0 and sp.cancel(-beta/alpha-b)==0
ts = [sp.Rational(1,j) for j in (2,3,4)]
A = sp.Matrix([[1,v,v**2] for v in ts])
obs = sp.Matrix([7,7+sp.Rational(4,3),7+sp.Rational(3,2)])
assert A.inv()*obs==sp.Matrix([7,12,-24])
assert sp.cancel((-12**2)/(2*sp.Integer(-24)))==3
print("PASS AQ4 simultaneous offsets, C=3 b=2 bias=7")
radii = [sp.Rational(4,9),sp.Rational(2,9),sp.Rational(1,9)]
values = [r-r**2 for r in radii]
assert values[0]-2*values[1]+values[2]==0 and values[0]!=values[1]
assert sp.simplify(sp.log(radii[0])-2*sp.log(radii[1])+sp.log(radii[2]))==0
assert P.diff(u).subs(u,sp.log(2))==0
assert P.diff(u,2).subs(u,sp.log(4))==0
print("PASS AQ5 turning slope, inflection and three-point affine coincidence")

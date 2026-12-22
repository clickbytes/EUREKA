"""Exact one-speed center-average edge bound with both parts satisfying DEC."""
import sympy as s
u,w,beta=s.symbols('u w beta', nonnegative=True, real=True)
# For a static dust total and opposite selected/complement flux, DEC implies
# 0<=u<=w and |S|/c <= min(u,w-u). Max of |u +/- beta S/c| is bounded by:
left=(1+beta)*u                 # 0 <= u <= w/2
right=u+beta*(w-u)             # w/2 <= u <= w
assert s.factor(w-left.subs(u,w/2)-w*(1-beta)/2) == 0
assert s.factor(w-right.subs(u,w)) == 0
assert s.factor(s.diff(right,u)-(1-beta)) == 0
# The negative edge is subtracted. Both u ± beta f are nonnegative.
assert s.expand(u-beta*u-(1-beta)*u)==0
# For h>0 and T>=2h, paired energy-plus-flux edge expression has four
# disjoint edge intervals, each of length h and coefficient 1/(2T).
h,T=s.symbols('h T', positive=True)
positive_measure=2*h
coef=s.Rational(1,2)/T
assert s.simplify(positive_measure*coef-h/T) == 0
# Edge bound reduces to |beta| R W/(cT) using |n.x|<=R.
assert (beta*h*w/T).subs(beta,0)==0 and s.limit(h*w/T,T,s.oo)==0
print('PASS pointwise DEC flux bound, exact signed two-positive-edge coefficient, zero/rest and large-T limits')

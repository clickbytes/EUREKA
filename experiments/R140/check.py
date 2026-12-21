import sympy as s
m,a,b,u,l,h = s.symbols('M a b u l h',positive=True)
r=a*(m+b)/(b*(m+a))
assert s.factor(a*b*(1-r)/(b*r-a)-m)==0
for x,d in [(a,m*(m+b)/(b*(m+a)**2)),(b,-a*m/(b**2*(m+a))),(m,a*(a-b)/(b*(m+a)**2))]:
    assert s.factor(r.diff(x)-d)==0
for t in (l,h):
    assert s.expand(s.cancel((t-r)*b*(m+a))-m*(t*b-a)+a*b*(1-t))==0
assert s.expand(3*(u-7)*(m+1)-(u-5)*(m+3)-2*((u-8)*m-3))==0
assert [3/s.Integer(x-8) for x in (11,9)]==[1,3]
assert (9-7)*4==8 and 9-8*s.Rational(9,12)==3
assert s.Rational(2,6)==s.Rational(1,3)
print('PASS inverse, monotonicities, endpoint inequalities, common rest, split alias and fourth point')

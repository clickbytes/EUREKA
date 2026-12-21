"""A11 analytical wavelength and time controls."""
import sympy as s
a = s.symbols('a',real=True)
g,Z,u,t,x,h,j,D,K = s.symbols('g Z u t x h j D K',positive=True)
L = (x,x+h,x+h+j)
y = tuple(a+g*Z*u*l for l in L)
def q(v):
    return s.cancel((v[1]-v[0])/(v[1]+v[0]))
assert s.factor(q(y).subs(a,0)-q(L))==0
assert s.solve(s.together(q(y)-q(L)),a)==[0]
assert [2*i for i in [2,3]]==[3+i for i in [1,3]]==[4,6]
assert q(list(map(s.Integer,[2,3])))==s.Rational(1,5)
assert q(list(map(s.Integer,[1,3])))==s.Rational(1,2)
assert s.factor((y[2]-y[0])/(y[1]-y[0])-(h+j)/h)==0
assert (y[1]-y[0]).subs(h,0)==0
assert all(s.simplify(v.xreplace({Z:t*Z,u:u/t})-v)==0 for v in y)
for sign in (-1,1):
    f = u+sign*K*t
    assert f.diff(t)==sign*K and f.subs(t,D)==u+sign*K*D
print('PASS doublet offset, affine pair, third line, repeated line, stretch alias and sharp endpoints')

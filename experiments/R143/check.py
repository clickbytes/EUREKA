import sympy as s
x,a,k,t,b,d,g=s.symbols('x a k t b d g',positive=True)
h=lambda z:s.sqrt(1+z*z)
for y in [h(x),(1+a*x)/h(a)]:
    v=y.diff(x)
    assert s.simplify(v*v+(y-x*v)**2-1)==0
    assert s.simplify((y-h(x)).subs(x,a))==0
    assert s.simplify((v-h(x).diff(x)).subs(x,a))==0
D=1/h(k*x)
assert s.simplify(k*(1-D).diff(k)/(1-D)-D*(1+D))==0
R=lambda u:u+(1-u)*g
assert s.factor(R(b)**2-R(d)**2-(b-d)*(1-g)*(R(b)+R(d)))==0
assert s.factor((1-d)*R(b)-(1-b)*R(d)-(b-d))==0
assert s.simplify(D.subs(x,t*x)-D.subs(k,k*t))==0
f=1+s.log(s.cosh(x))
assert s.series(f.diff(x)**2+(f-x*f.diff(x))**2-1,x,0,6).removeO()==x**4/12
print('PASS norm, tangencies, shape elasticity, simultaneous norms, time recovery, gain alias and non-root')
ratio=R(b)/R(d)
assert s.factor((b-ratio*d)/(ratio*(1-d)-(1-b))-g)==0
assert s.simplify(h(x).diff(x,2)-1/h(x)**3)==0
assert s.factor((1-(1-b))+(1-b)*((D-b)/(1-b))-D)==0
print('PASS time-free inverse, curvature jump and calibrated rate map')

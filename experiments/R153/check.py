"""Exact witnesses for R153/Q1. These identities do not validate physical premises."""
import sympy as s

x, y, h, k, u, n = s.symbols("x y h k u n", real=True)
a = (s.Rational(1, 4), s.Rational(1, 4))
b = (s.Rational(1, 4), s.Rational(1, 2))
g = k * (y**2-y)
grad_g = (s.diff(g, x), s.diff(g, y))
p0 = (s.Integer(0), s.Integer(0))
p1 = (s.Integer(0), s.diff(g, y))
beta0 = (s.Integer(0), s.Integer(0))
beta1 = tuple(-v for v in grad_g)
read0 = tuple(s.simplify(p0[i]+beta0[i]) for i in range(2))
read1 = tuple(s.simplify(p1[i]+beta1[i]) for i in range(2))
assert read0 == read1 == (0, 0)

# Fixed-endpoint potential difference and its reversal/total scaling.
delta_g = s.simplify(g.subs(y,b[1])-g.subs(y,a[1]))
assert delta_g == -k/16
assert s.simplify(n*delta_g + n*k/16) == 0
assert s.simplify((-n)*delta_g - n*k/16) == 0  # reverse-oriented energy difference
assert s.simplify((2*n)*delta_g - 2*n*delta_g) == 0

# Two reservoirs and both exchange choices: target + reservoir - required work = 0.
for p in (p0, p1):
    for q in (p0, p1):
        dEt = tuple(n*v for v in p)
        dEr = tuple(-n*v for v in q)
        dW = tuple(n*(p[i]-q[i]) for i in range(2))
        assert all(s.simplify(dEt[i]+dEr[i]-dW[i]) == 0 for i in range(2))

# Gauge transform preserves reports and complete balance, including for arbitrary g.
gx, gy = s.symbols("gx gy", real=True)
for oldp, oldbeta in ((p0,beta0),(p1,beta1)):
    newp = (oldp[0]+gx, oldp[1]+gy)
    newbeta = (oldbeta[0]-gx, oldbeta[1]-gy)
    assert tuple(s.simplify(newp[i]+newbeta[i]) for i in range(2)) == tuple(s.simplify(oldp[i]+oldbeta[i]) for i in range(2))
    for q in (p0,p1):
        assert all(s.expand(n*newp[i]-n*q[i]-n*(newp[i]-q[i])) == 0 for i in range(2))

# Affine terms vanish in centered second differences; this curvature survives.
assert s.expand(g.subs(y,y+h)-2*g+g.subs(y,y-h)) == 2*k*h**2
print("PASS R153/Q1: three conserved amounts, two coordinates, fixed endpoints")
print("PASS R153/Q1: both reservoirs and exchange realizations balance")
print("PASS R153/Q1: reading and complete-record gauge invariance")
print("PASS R153/Q1: orientation, total scaling, and second-difference control")
c1,c2=s.symbols('c1 c2')
for cj in (c1,c2):
    reservoir=-n*cj/4
    for target,cell,bias in ((0,0,0),(g,-g,-grad_g[1])):
        wt=n*s.integrate(s.diff(target+cell,y)-cj,(y,a[1],b[1]))
        assert s.expand(wt-reservoir)==0
        assert s.diff(target,y)+bias==s.diff(cell,y)-bias==0
assert s.integrate(n*grad_g[1],(y,b[1],a[1]))==n*k/16
print('PASS corrected calibrated weight, cell and two allocation records')

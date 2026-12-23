"""E-036. Exact stationary absorber force hull and sensor checks."""
import sympy as sp

x,M,s,a = sp.symbols("x M s a", real=True)
Q = sp.Rational
t = 1-sp.sqrt(2)
c,e = -2*t,t**2
assert sp.expand(c*x+e+x*x-(x-t)**2) == 0
assert sp.expand(c*x+e-x*x-(1-x)*(x+e)) == 0
top = s*(1-s)/(1+s)
assert sp.simplify(top.diff(s).subs(s,-t)) == sp.simplify(top.subs(s,-t)-e) == 0
assert sp.simplify(top.diff(s,2)+4/(1+s)**3) == 0
assert top.subs(s,0) == top.subs(s,1) == 0
assert top.subs(s,Q(1,2)) == top.subs(s,Q(1,3)) == Q(1,6)
# Excess mass on the two branches of u=max(a,M+b).
b = s-a
low = (M+s)**2/(1+2*M+s)
den = 1+s-2*M
high = (s-M**2)/den
assert sp.cancel((M+b)**2/a+b-1-(1+2*M+s)*(low-a)/a) == 0
assert sp.cancel(a+(a-M)**2/b-1-den*(a-high)/b) == 0
assert sp.cancel(high-(M+s)/2-(s-M)*(1-s)/(2*den)) == 0
assert sp.cancel(high-s+(s-M)**2/den) == 0

def check_atoms(atoms,m,second,force):
    assert all(-1 <= v <= 1 and w >= 0 for v,w in atoms)
    for kernel,target in ((lambda v:1,1),(lambda v:v,m),(lambda v:v**2,second),
                          (lambda v:v*abs(v),force)):
        assert sum(w*kernel(v) for v,w in atoms) == target

check_atoms([(Q(2,3),Q(9,10)),(-1,Q(1,10))],Q(1,2),Q(1,2),Q(3,10))
check_atoms([(1,Q(1,2)),(0,Q(1,2))],Q(1,2),Q(1,2),Q(1,2))
# Strictly positive leftover at zero. Endpoints tested separately.
check_atoms([(1,Q(1,4)),(-1,Q(1,4)),(0,Q(1,2))],0,Q(1,2),0)
for sign in (-1,1):
    check_atoms([(sign,1)],sign,1,sign)
    for y in (Q(0),Q(1,3),Q(1,2),Q(1)):
        check_atoms([(sign,y/(1+y)),(-sign*y,1/(1+y))],0,y,sign*top.subs(s,y))
    atoms = [(d*Q(i,3),Q(1,6)+sign*d*Q(k,60))
             for i,k in enumerate((5,-4,1),start=1) for d in (-1,1)]
    check_atoms(atoms,0,Q(14,27),-sign*Q(1,135))
    assert sum(w*v**3 for v,w in atoms) == 0
residual = x*x-x/3-2*x**3/3
assert sp.expand(residual-x*(1-x)*(2*x-1)/3) == 0
for point in sp.solve(residual.diff(x),x):
    assert sp.simplify(residual.subs(x,point)**2-3/sp.Integer(54)**2) == 0
print("PASS F04 envelope, minimal masses, split branches, zero flux, odd collision and cubic certificate")

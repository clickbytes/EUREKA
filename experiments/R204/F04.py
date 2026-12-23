"""R204/F04. Exact continuum control, hybrid mismatch and network check."""
import sympy as s

U0,x,p,c,q,z,U,M,w,Q = s.symbols("U0 x p c q z U M w Q", positive=True)
b = s.Symbol("b", real=True)
a = 1-b+b*q
ratio = b*(1-q)+s.sqrt(z**2+a**2)
assert s.simplify(s.diff(ratio,q)-b*(a/s.sqrt(z**2+a**2)-1)) == 0
E = s.sqrt((p*c)**2+M**2)
g = M/E
R = b+(1-b)*g
beta = p*c/E
assert s.simplify(beta**2+((R-b)/(1-b))**2-1)==0
res = beta**2+R**2-1
assert s.simplify(res-b*(1-g)*(b+(2-b)*g)) == 0
H = b*x+E.subs(M,U0+(1-b)*x)
assert s.simplify(s.diff(H,x)-R.subs(M,U0+(1-b)*x)) == 0
assert s.simplify(s.diff(H,p)-c*beta.subs(M,U0+(1-b)*x)) == 0
assert s.diff(H,p,x) == s.diff(H,x,p)
hybrid = s.diff(R.subs(M,U),p)-s.diff(c*beta.subs(M,U),U)
assert s.simplify(hybrid - b*c**2*p*U/((p*c)**2+U**2)**s.Rational(3,2)) == 0
example = {p:3/c, M:4, b:s.Rational(1,2)}
assert [h.subs(example) for h in (beta,g,R,res)] == list(map(s.Rational,["3/5","4/5","9/10","17/100"]))
assert res.subs(p,0)==0 and R.subs(b,1)==1
d=s.Symbol("d", nonzero=True)
Mp = M+(1-b)*d
Ep = E.subs(M,Mp)
assert s.expand(Ep**2-E**2-d*(1-b)*(Mp+M))==0
# Final positive inertial energy w = U - delta. Differentiate in delta.
F=s.sqrt(w**2+Q**2)
A=F-w
assert s.simplify((Q**2-A**2)/(2*A)-w)==0
assert s.simplify(s.diff(A,w,2)-Q**2/F**3)==0
# Rank two, minimum singular value 1 and equality at a scaled share vector.
S=s.Matrix([[-1,0],[1,-1],[0,1]])
assert set((S.T*S).eigenvals()) == {1,3}
h=s.Matrix([-1,0,1])/2
assert S*S.T*h == h and S.T*s.ones(3,1) == s.zeros(2,1)
assert (S.T*h).norm() == h.norm()
# Relaxed corner (1/2,1/2) with slope minimum 1/5 at U=4, Q=3.
assert (1-w/F).subs({w:4,Q:3}) == s.Rational(1,5)
assert s.Rational(1,2)+s.sqrt(85)/2-5 > s.Rational(1,10)
print("PASS F04 calibration, homogeneity, signed secant, hybrid, network sharpness")

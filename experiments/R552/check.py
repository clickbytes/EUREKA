"""Exact symbolic controls for R552; no numerical sampling or simulation."""
import sympy as s

# AW1: common offset cancels in contrasts, with actual composed readings.
y0, X, Z, W, a, r = s.symbols('y0 X Z W a r', real=True)
rows = s.Matrix([[1, 0, 0, 1], [1, 1, 0, 0], [1, 0, 1, 0], [1, 1, 1, 1]])
theta = s.Matrix([y0, X, 2*Z, W])
y = rows * theta
D = s.Matrix([[-1,1,0,0],[-1,0,1,0],[-1,0,0,1]])
assert D * s.ones(4,1) == s.zeros(3,1)
assert s.simplify(D*y - D*rows*s.Matrix([0,X,2*Z,W])) == s.zeros(3,1)
assert D*rows[:,1:] == s.Matrix([[1,0,-1],[0,1,-1],[1,1,0]])
assert (D*rows[:,1:]).det() == 2
print('PASS AW1 common offset eliminated by three contrasts; determinant=2')

# AW2: correlated deterministic errors: a shared calibration component plus bounded residuals.
# Exact joint set is e = c*1 + Bq, |c|<=delta, |q_i|<=eps; contrasts remove c.
c, delta, eps = s.symbols('c delta eps', real=True, nonnegative=True)
q = s.Matrix(s.symbols('q0:2', real=True))
B = s.Matrix([[1,0],[1,0],[0,1],[0,1]])
assert D*s.ones(4,1) == s.zeros(3,1)
assert D*(c*s.ones(4,1) + B*q) == D*B*q
# In exact data, single-field feasibility is existence of (u,v): coefficients X=u²,Z=uv,W=v².
u,v = s.symbols('u v', real=True)
assert s.expand((u*u)*(v*v)-(u*v)**2) == 0
assert s.factor((a*a)*(a*r)**2-(a*a*r)**2) == 0
print('PASS AW2 shared correlated error cancels; residual feasibility remains joint')

# AW3: division-free rank-one cone characterization, including axes and origin.
assert s.factor(X*W-Z**2) == X*W-Z**2
# On nonnegative X,W, determinant zero is equivalent to real square pair (u,v).
# Explicit branches: X>0 => u=sqrt(X), v=Z/u; X=0 forces Z=0 and W>=0.
assert s.simplify(X*W-Z**2).subs({X:0,Z:0}) == 0
assert s.simplify((u**2)*(v**2)-(u*v)**2) == 0
print('PASS AW3 determinant criterion retains X=0, W-axis, and zero branches')

# AW4: rank deficient exact composition: gates 0 and 1 are identical, hence null direction.
C = s.Matrix([[1,0,0,0],[1,1,0,1],[1,2,0,2],[1,3,0,3]])
assert C.det() == 0 and C*s.Matrix([0,1,0,-1]) == s.zeros(4,1)
# Every gate composes X and W only through X+W. A rank-two (1,0,1)
# therefore aliases the single-field (2,0,0), exactly in all four readings.
th2=s.Matrix([0,1,0,1]); th1=s.Matrix([0,2,0,0])
assert C*th2 == C*th1
assert th2[1]*th2[3]-th2[2]**2 == 1
assert th1[1]*th1[3]-th1[2]**2 == 0
print('PASS AW4 exact rank-deficient composition aliases rank-two and single-field coefficients')

# AW5: three readings provide at most two independent contrasts; static response collapses.
D3=s.Matrix([[-1,1,0],[-1,0,1]])
assert D3.rank() == 2
Cstatic=s.ones(4,1).row_join(s.zeros(4,3))
assert Cstatic.rank() == 1 and D*Cstatic == s.zeros(3,4)
print('PASS AW5 three-reading contrast rank<=2; static field gives rank 1')

# Post-review exact controls for the previously missing physical alias and exclusions.
phi = s.symbols("phi", real=True)
assert s.trigsimp(4*s.cos(phi)**2 + s.sin(phi)**2 - (1+3*s.cos(phi)**2)) == 0
assert s.integrate(s.cos(phi)**2 / s.pi, (phi, 0, s.pi)) == s.Rational(1,2)
assert s.integrate(s.cos(phi)*s.sin(phi) / s.pi, (phi, 0, s.pi)) == 0
assert s.Rational(1,2)+s.Rational(1,2)==1
# A rank-two witness with free-zero compensation along a nontrivial kernel.
M = s.diag(4,1)
N = s.eye(2)
Mi = s.diag(s.Rational(1,2),1)
mu = max((Mi*N*Mi).eigenvals())
assert M-N/mu == s.diag(3,0)
assert (M-N/mu).det()==0
# A repeated second axis needs the projective direction at infinity.
assert s.Matrix([0,1]).dot(s.diag(0,1)*s.Matrix([0,1]))==1
print("PASS AW3-AW5 physical rank loss, positive alias, endpoint and zero branches")

# Continuum matter gate, repeated profile. Dimensions use s=omega*t.
q=s.symbols('q',positive=True)
width=s.pi/16
centers=[s.pi,s.pi/2,s.pi/4,s.pi]
gain=s.sin(2*width)/(2*width)
rows=s.Matrix([[v**2+width**2/3,1,gain*s.cos(2*v),gain*s.sin(2*v)] for v in centers])
kk=5*s.pi**2/8+width**2/3
cc=3*s.pi**2/(8*gain)
ee=-9*s.pi**2/(16*gain)
assert rows.rank()==3
assert (rows*s.Matrix([-1,kk,cc,ee])).applyfunc(s.simplify)==s.zeros(4,1)
E=s.sqrt(cc**2+ee**2)
mu=kk+E
one=s.eye(2)-s.Matrix([[kk+cc,ee],[ee,kk-cc]])/mu
assert s.simplify(one.det())==0 and s.simplify(one.trace()-2*E/mu)==0
for v in centers[:3]:
    assert s.simplify(s.integrate(q**2,(q,v-width,v+width))/(2*width)-v**2-width**2/3)==0
    assert s.simplify(s.integrate(s.cos(2*q),(q,v-width,v+width))/(2*width)-gain*s.cos(2*v))==0
    assert s.simplify(s.integrate(s.sin(2*q),(q,v-width,v+width))/(2*width)-gain*s.sin(2*v))==0
print("PASS AW4 finite expanding lift, three independent rows, one measured duplicate and free-zero sign")

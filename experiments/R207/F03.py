"""E-025. Exact local rank, divergence, spectral and stress controls."""
import sympy as s

k, phi, xi, X, V, Vp, R = s.symbols('kappa phi xi X V Vp R', real=True)
F = 1/k-xi*phi**2
A = s.Matrix([[k*F,6*k*xi*phi],[-xi*phi,1]])
rhs = s.Matrix([-k*((6*xi-1)*X-4*V),Vp])
D = 1+k*xi*(6*xi-1)*phi**2
assert s.expand(A.det()-D) == 0
residual = A*s.Matrix([R,Vp+xi*phi*R])-rhs
assert s.expand(residual[0]-D*R-k*((6*xi-1)*X+6*xi*phi*Vp-4*V)) == 0
assert residual[1] == 0 and D.subs(xi,s.Rational(1,6)) == D.subs(phi,0) == D.subs(xi,0) == 1
at_D = {k:1,xi:s.Rational(1,12),phi:s.sqrt(24)}
critical = A.subs(at_D)
assert F.subs(at_D) == -1 and critical.rank() == 1
assert critical*s.Matrix([1,s.sqrt(24)/12]) == s.zeros(2,1)
assert critical.row_join(s.Matrix([1,0])).rank() == 2
at_F = {**at_D,phi:s.sqrt(12)}
assert F.subs(at_F) == 0 and A.subs(at_F).det() == s.Rational(1,2)
# Zero gradient, R=V=Vp=0 and trace-free Hessian pass the scalar pair.
metric, Hess = s.diag(-1,1,1,1), s.diag(0,1,-1,0)
source = (-2*xi*phi*Hess).subs(at_F)
assert (metric*source).trace() == 0 and source != s.zeros(4)
# One component, q = Ric_{nu lambda} grad^lambda phi.
q, d, Y = s.symbols('q d Y')
divS = (Y-Vp)*d-2*xi*phi*q
divFG = -2*xi*phi*(q-R*d/2)
assert s.expand(divS-divFG-(Y-Vp-xi*R*phi)*d) == 0
assert divS.subs({Y:0,Vp:0,d:0,q:1,xi:1,phi:1}) == -2

x, m, l, u = s.symbols('x m l u',nonnegative=True)
def f(x):
    return s.S.One/(1+x)

tangent = f(m)-(x-m)/(1+m)**2
chord = (1+l+u-x)/((1+l)*(1+u))
assert s.cancel(f(x)-tangent-(x-m)**2/((1+x)*(1+m)**2)) == 0
assert s.cancel(f(x)-chord-(x-l)*(x-u)/((1+x)*(1+l)*(1+u))) == 0
assert s.cancel(-f(x)+1-x/(1+x)) == 0
Q = s.Rational
grid = (0,1,Q(16,9),4)
assert Q(10,27)+Q(17,27)*grid[2] < 2
assert Q(9,10)*grid[2]+Q(1,10)*4 == 2
for mean, lower, upper in [(0,-1,-1),(1,-Q(4,5),-Q(1,2)),
                           (Q(16,9),-Q(29,45),-Q(9,25)),(2,-Q(3,5),-Q(43,125)),
                           (4,-Q(1,5),-Q(1,5)),(Q(19,10),-Q(31,50),-Q(439,1250)),
                           (Q(21,10),-Q(29,50),-Q(421,1250))]:
    values = [-chord.subs({l:i,u:j,x:mean}) for i in grid for j in grid if i<=mean<=j and i<j]
    assert (min(values),max(values)) == (lower,upper)
assert -f(Q(21,10)) == -Q(10,31) and -f(0) == -1

# Product rule for each diagonal summand and explicit spherical equilibrium.
r,t,a,p = s.symbols('r t a p', positive=True)
origin = s.Function('X')(t)
g,T = (s.Function(name)(t,r) for name in ('g','T'))
balance = ((r-origin)*g).diff(t).subs(g.diff(t),-T.diff(r))+((r-origin)*T).diff(r)
assert s.expand(balance-T+origin.diff(t)*g) == 0
area, volume, tension = 4*s.pi*a**2,4*s.pi*a**3/3,p*a/2
assert s.expand(2*s.pi*a*tension-p*s.pi*a**2) == 0
assert s.expand(3*p*volume-2*tension*area) == 0
assert s.expand(a*p*area-3*p*volume) == 0
print("PASS F03 rank, tensor obstruction, divergence, spectral grid and error interval, wall and cut")

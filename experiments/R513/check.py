"""Sharp minimax clock differences at fixed amplitude, exact controls."""
from math import sin
import sympy as s

z, p, U = s.symbols('z p U', positive=True)
c, t = s.cos(2*z), s.sin(2*z)
left, mid, right = s.Matrix([c,-t]), s.Matrix([1,0]), s.Matrix([c,t])
area2 = s.Matrix.hstack(mid-left, right-left).det()
assert s.trigsimp(area2 - 4*s.sin(z)**2*t) == 0
assert s.trigsimp((mid-left).dot(mid-left) - 4*s.sin(z)**2) == 0
assert s.trigsimp((right-left).dot(right-left) - 4*t**2) == 0
x = s.symbols('x', real=True)
assert s.factor(s.diff(x*(1-x**2),x)) == 1-3*x**2
assert (2*(1-x**2)).subs(x,s.Rational(1,2)) == s.Rational(3,2)
assert (4*x*(1-x**2)).subs(x,s.Rational(1,2)) == s.Rational(3,2)
assert s.trigsimp((mid-left).dot(s.Matrix([s.cos(z),-s.sin(z)]))) == 0

def readings(phase):
    return s.Matrix([U*(1+s.cos(phase+(2*j-3)*z))/2 for j in range(4)])


D = s.Matrix([[1,-2,1,0], [0,1,-2,1]])
assert D*s.Matrix([1,1,1,1]) == D*s.Matrix([0,1,2,3]) == s.zeros(2,1)
for j, val in enumerate(D*readings(p)):
    assert s.trigsimp(val+2*U*s.sin(z)**2*s.cos(p+(2*j-1)*z)) == 0
assert s.trigsimp((s.cos(p-z)**2+s.cos(p+z)**2)/2 -
                  s.sin(z)**2 - s.cos(2*z)*s.cos(p)**2) == 0
S, t0 = s.symbols("S t0", real=True)
assert D*s.Matrix([S,-S,-S,S])/2 == s.Matrix([S,S])
assert D*s.Matrix([t0,-t0,t0,-t0])/4 == s.Matrix([t0,-t0])
residual = U*s.sin(z)**3/2*s.Matrix([-1,1,-1,1])
assert all(s.trigsimp(v) == 0 for v in D*(readings(s.pi/2)-residual))
assert s.trigsimp((D*readings(s.pi/2+z))[0]) == 0
for alias in (0, s.pi/2, s.pi):
    assert D*readings(s.pi/2+alias).subs(z,alias) == s.zeros(2,1)
print('PASS K1-K3 and K5')
N = 6*(67.4/977.8e9)**2*.315*.0085
for m in (7.4e-30, 5.08e-29):
    omega = m*3.15576e7/6.582119569e-16
    step = omega*10
    amp = N/(2*omega**2)
    assert 0 < step < .01
    print(m, 'constant and affine thresholds', amp*sin(step)**2/4, amp*sin(step)**3/4)

# Four-reading residual set, using a common slope interval.
from itertools import combinations
v, w = s.symbols('v w', real=True)
Y = [0, 0, v, 2*v+w]
slopes = [(s.Rational(1, j-i)*(Y[j]-Y[i]), s.Rational(2, j-i))
          for i,j in combinations(range(4),2)]
# Pairwise slope interval overlap gives a lower bound on admissible error.
forms = [(m-n)/(a+b) for (m,a),(n,b) in combinations(slopes,2)]
extreme = [v/4, w/4, (2*v+w)/6, (v+2*w)/6]
assert all(any(s.expand(f-e)==0 or s.expand(f+e)==0 for f in forms) for e in extreme)
# Check redundant inequalities at every vertex of the normalized strip polygon.
vertices = set()
for l, m in combinations(extreme+[-e for e in extreme], 2):
    sol = s.solve([l-1,m-1], (v,w), dict=True)
    if sol and all(abs(e.subs(sol[0])) <= 1 for e in extreme):
        vertices.add((sol[0][v],sol[0][w]))
assert len(vertices) == 8
for pair in vertices:
    assert all(abs(f.subs({v:pair[0],w:pair[1]})) <= 1 for f in forms)
print('PASS R513')

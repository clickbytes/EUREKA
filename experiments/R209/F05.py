"""E-037. Exact boost, scan, finite-probe null and noisy CDF controls."""
import sympy as s

Q = s.Rational
x,b = s.symbols('mu beta', real=True)
h,u = s.symbols('h u',positive=True)
beam = s.Matrix([1,x])
boost = s.Matrix([[1,-b],[-b,1]])
tensor = boost*beam*beam.T*boost.T
assert s.expand(tensor[0,0]-(1-b*x)**2) == s.expand(tensor[1,1]-(x-b)**2) == 0
assert s.simplify(tensor[1,0]/tensor[0,0]-(x-b)/(1-b*x)) == 0
assert (boost*s.diag(1,u**2)*boost.T)[0,1].expand() == -b-b*u**2
root = u*(1-u)/(1+u)
assert s.cancel(u**2*(1-root)**2-(u**2+root)**2) == 0
uniform = (s.integrate((x-b)**2,(x,b,1))-s.integrate((x-b)**2,(x,-1,b)))/2
assert s.expand(uniform+b+b**3/3) == 0 and uniform.diff(b,3) == -2
# Each unit atom has left and right curvature +2 and -2.
assert ((x-b)**2).diff(b,2) == 2 and (-(x-b)**2).diff(b,2) == -2
# Endpoint weights 1/5 and 1/2, plus an interior atom of mass 3/10.
left = -(1+b)**2/5+3*b**2/10+(1-b)**2/2
right = left-6*b**2/10
assert (2-left.diff(b,2))/4 == Q(1,5)
assert (left.diff(b,2)-right.diff(b,2))/4 == Q(3,10)
assert (right.diff(b,2)+2)/4 == Q(1,2)

def scan(atoms,v):
    return sum(w*(m-v)*abs(m-v) for m,w in atoms)

A = [(Q(11,16),Q(1,2)),(Q(13,16),Q(1,2))]
B = [(Q(5,8),Q(1,8)),(Q(3,4),Q(3,4)),(Q(7,8),Q(1,8))]
for k in range(3):
    assert sum(w*m**k for m,w in A) == sum(w*m**k for m,w in B)
for v in (-Q(1,2),0,Q(1,2)):
    assert scan(A,v) == scan(B,v)
assert scan(B,Q(13,16))-scan(A,Q(13,16)) == Q(1,1024)
grid = s.Matrix([[scan([(Q(i,3),1)],Q(j,4)) for i in (-3,-1,1,3)] for j in (-3,-1,1,3)])
assert grid.det() != 0
assert 2*s.integrate(u*(h-u),(u,0,h))/h**2 == h/3
# Observed neighboring triangular averages use a shared central K reading.
err = s.symbols('e0:5')
def shift(i):
    return -(err[i]-2*err[i+1]+err[i+2])/(4*h**2)

assert s.expand(shift(2)-shift(0)-(err[0]-2*err[1]+2*err[3]-err[4])/(4*h**2)) == 0
step,eps = Q(1,4),Q(1,1024)
data = [uniform.subs(b,(j-2)*step)+eps*sign for j,sign in enumerate([1,-1,0,1,-1])]
def cdf(i):
    return (2-(data[i]-2*data[i+1]+data[i+2])/step**2)/4

lo,hi = cdf(0)-eps/step**2,cdf(2)+eps/step**2
assert 0 < lo < Q(1,2) < hi < 1
assert hi-lo == Q(39,128) > step+2*eps/step**2
assert hi-lo == step+7*eps/(2*step**2)
print("PASS F05 boost, roots, endpoint atoms, finite aliases, grid rank and corrected noisy width")

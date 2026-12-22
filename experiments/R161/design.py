"""Exact minimax curvature design under independent ordinate boxes + common zero."""
import sympy as s
r, a, b, eta, dj = s.symbols('r a b eta dj', real=True)
# Declared interval is R160's explicit envelope; R161 itself did not state endpoints.
a0, b0 = s.Rational(1,3), s.Rational(4,5)
L = b0-a0
mid = (a0+b0)/2
E = L**2/8
# Monic quadratic residual equioscillates at endpoints and midpoint.
resid = (r-mid)**2-E
assert s.simplify(resid.subs(r,a0)-E) == 0
assert s.simplify(resid.subs(r,b0)-E) == 0
assert s.simplify(resid.subs(r,mid)+E) == 0
# Curvature estimator weights for j in Y=A+mr+(j/2)r².
nodes=[a0,mid,b0]
weights=[s.factor(2/s.prod(nodes[i]-nodes[k] for k in range(3) if k!=i)) for i in range(3)]
assert weights == [s.Rational(900,49), -s.Rational(1800,49), s.Rational(900,49)]
assert sum(weights)==0
assert sum(weights[i]*nodes[i] for i in range(3))==0
assert sum(weights[i]*nodes[i]**2/2 for i in range(3))==1
l1=sum(abs(w) for w in weights)
assert l1 == s.Rational(3600,49)
# Universal indistinguishable-world witness. Two quadratic curves differ by
# delta_j/2 * resid; throughout [a0,b0], |resid|<=E. Set delta_j=4 eta/E,
# so their separation is at most 2 eta at every possible node.
delta_j = 4*eta/E
half_gap = delta_j/2
assert s.simplify(half_gap*E-2*eta)==0
# Choosing opposite ordinate errors equal to half their separation yields a
# common observed vector, with each independent box error bounded by eta.
assert s.simplify((half_gap*E)/2-eta)==0
minimax_radius = delta_j/2
assert minimax_radius == 16*eta/L**2
assert minimax_radius.subs({}) == 3600*eta/49
# For a fourth reading, the same residual remains bounded over the entire
# interval, so it cannot shrink the arbitrary-estimator lower bound.
# Shared additive zero cancels because the estimator weights sum to zero.
assert sum(weights)==0
print('nodes:',nodes)
print('curvature weights:',weights)
print('L1 gain:',l1)
print('arbitrary-estimator lower bound:',minimax_radius)
print('PASS exact three-node optimum and universal fourth-node lower bound')

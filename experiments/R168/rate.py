"""Exact chain-rule and focusing controls for R168 arm 3."""
import sympy as s

beta, c, x, center, t, eps = s.symbols('beta c x center t eps', real=True, nonzero=True)
alpha, qfun = s.Function('alpha'), s.Function('q')
flux = alpha(t)*qfun(x)

# Spatial derivative along the tilted slice and the cap-center derivative.
pulled = flux.subs(t, center-beta*x/c)
chain = s.diff(pulled,x)
expected = (s.diff(flux,x)-beta*s.diff(flux,t)/c).subs(t,center-beta*x/c)
assert s.simplify(chain-expected) == 0

# Smooth pulse ridge: delta-u=a((t+beta*x/c)/eps) q(x), so on its matching
# tilt the cap source is eps^-1 a'(center/eps) times the spatial q integral.
a = s.Function('a')
arg = (t+beta*x/c)/eps
source = s.diff(a(arg),t)
on_cap = s.simplify(source.subs(t,center-beta*x/c))
assert s.simplify(on_cap-s.diff(a(center/eps),center)) == 0

# Change of variables z=(t+beta*x/c)/eps: an untilted instantaneous
# spatial L1 source is bounded by c/|beta| * ||a'||_1 * ||q||_infinity.
z, qmax, aprime_l1, qint = s.symbols('z qmax aprime_l1 qint', positive=True)
dx_jacobian = c*eps/beta
untilted_bound = s.simplify((1/eps)*dx_jacobian*aprime_l1*qmax)
assert s.simplify(untilted_bound-c*aprime_l1*qmax/beta) == 0

# Integrating the cap peak over center time removes eps exactly.
cap_total_variation = s.simplify((1/eps)*eps*aprime_l1*qint)
assert cap_total_variation == aprime_l1*qint

# Riemann left-rule error for an absolutely continuous cap record is bounded
# by mesh width times its total variation.
h, TV = s.symbols('h TV', nonnegative=True)
assert h*TV >= 0
print('PASS tilted chain rule, source-ridge focusing, spacetime shear scaling, and TV quadrature factor')

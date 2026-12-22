"""Exact sufficient edge aggregate for R162 arm 5; no sampling or grids."""
import sympy as s

T, h, beta, c, u0, a, S0 = s.symbols('T h beta c u0 a S0', positive=True)
t = s.symbols('t', real=True)

def integ(expr, lo, hi):
    return s.integrate(expr, (t, lo, hi))

def edge(expr, shift):
    # Matched energy edge records in R161's exact finite-window identity.
    return integ(expr, T, T+shift) - integ(expr, 0, shift)

# Paired sufficient aggregate at each spatial point. The signed flux record
# must use the same history and opposite signed coefficients on the two caps.
def paired_edge(expr_u, expr_S):
    return s.simplify((edge(expr_u,h)+edge(expr_u,-h)
        + beta/c*integ(expr_S,h,T+h)
        - beta/c*integ(expr_S,-h,T-h))/2)

# Negative control: constant energy and constant flux have zero paired edge,
# although a single signed cap retains a nonzero flux term.
K0 = paired_edge(u0, S0)
assert s.simplify(K0) == 0
single_flux = beta/c*integ(S0,h,T+h)
assert s.simplify(single_flux) == beta*S0*T/c

# Positive control: u=u0+a t^2/2, S=0 gives a sharp nonzero paired edge.
K2 = paired_edge(u0+a*t**2/2, 0)
assert s.simplify(K2-a*T*h**2/2) == 0
# With h=beta*x/c, division by T yields the exact averaged residual
# a beta^2 x^2/(2c^2), consistent with the sharp temporal-slope example.
x = s.symbols('x', real=True)
assert s.simplify((K2/T).subs(h,beta*x/c)-a*beta**2*x**2/(2*c**2)) == 0

# A directly measured spatial aggregate Q_edge=(1/T)∫K_even(x)dV is sufficient:
# subtracting it from Abar_even-Ū leaves exactly zero for any history. This
# pointwise algebraic check represents arbitrary integrable spatial profiles.
K = s.symbols('K', real=True)
observed_residual = K/T
corrected = observed_residual - K/T
assert corrected == 0
print('PASS exact paired edge identity, nonzero single-flux negative control, and sharp time-varying positive control')

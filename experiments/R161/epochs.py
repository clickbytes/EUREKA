"""Exact finite-cap alias for R161 arm 4; no sampling or grids."""
import sympy as s

t, x, c, R = s.symbols('t x c R', positive=True, nonzero=True)
tau1, tau2, beta, eps = s.symbols('tau1 tau2 beta eps', real=True)

# Arbitrary finite collection of measured center times and signed longitudinal
# tilts. Each cap is t = tau - beta*x/c. A product factor vanishes on it.
records = [(tau1, beta), (tau1, -beta), (tau2, s.Integer(0))]
G = s.prod((t-tau+b*x/c)**2 for tau, b in records)
for tau, b in records:
    assert s.factor(G.subs(t, tau-b*x/c)) == 0

# A concrete distinct interior point can be chosen off all measured planes;
# this witness shows the polynomial is not identically zero. Keep x=R/2 and
# choose t= tau1 + 3 R/c, beta=1/2, tau2=tau1+R/c.
Gtest = G.subs({x:R/2, t:tau1+3*R/c, beta:s.Rational(1,2), tau2:tau1+R/c})
assert s.simplify(Gtest) != 0

# Overlap changes nothing: cap functions are pointwise zero, so integrating
# over intersecting sampled caps still gives exactly zero perturbation.
delta_energy_on_cap = eps*G.subs(t, tau1-beta*x/c)
assert s.simplify(delta_energy_on_cap) == 0

# A bounded compact spatial density and smooth cutoff multiply G in practice.
# On a finite compact spacetime support G is bounded, so any baseline strict
# DEC margin dominates a sufficiently small |eps|. No positive lower bound on
# the perturbation's amplitude follows from the observations.
print('PASS finite signed tilted-cap null, overlap, zero-speed control, and nonzero off-cap witness')

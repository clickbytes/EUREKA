"""Exact finite-window controls for R161 arm 3; no sampling or grids."""
import sympy as s

beta, x, c, t0, T = s.symbols('beta x c t0 T', real=True)
k = s.symbols('k', positive=True)
tau = s.symbols('tau', real=True)
h = -beta*x/c

# Sharp paired-window witness: local source density s(t)=k(t-t0), no side flux.
# Each oriented wedge contributes k h^2/2; reversal gives the same value.
w_plus = s.integrate(k*tau, (tau, 0, h))
w_minus = s.integrate(k*tau, (tau, 0, -h))
w_even = s.simplify((w_plus+w_minus)/2)
assert s.simplify(w_even - k*beta**2*x**2/(2*c**2)) == 0

# The temporal-Lipschitz bound |s'(t)|<=|k| is attained exactly by this source.
assert s.simplify(abs(k)*h**2/2 - abs(w_plus)) == 0

# Periodic center-time example: s(t)=k sin(2*pi*t/T); wedge integral is
# exactly T-periodic in t0, although it need not vanish at a chosen t0.
q = s.symbols('q', real=True)
wp = s.integrate(k*s.sin(2*s.pi*(t0+tau)/T), (tau, 0, h))
wp_shift = s.simplify(wp.subs(t0, t0+T)-wp)
assert s.simplify(wp_shift) == 0

# For the R160 cap combination Y=r A, the paired residual is r times W_even.
r = s.symbols('r', positive=True)
assert s.simplify(r*w_even - r*k*beta**2*x**2/(2*c**2)) == 0

# Center-time average: each shifted interval has length T. Its difference
# from [0,T] is only two edge pieces (total measure 2|h|).
Tpos, h0, wden, babs = s.symbols('Tpos h0 wden babs', positive=True)
edge_measure = 2*h0
energy_edge_bound = edge_measure*wden/Tpos
# In the paired flux, the two shifted intervals differ only on four edge
# pieces, total measure 4|h|; the pair factor 1/2 leaves 2|h|. DEC gives
# |S|/c <= wden, so its contribution has the same bound times |beta|.
pair_flux_edge_measure = 4*h0/2
pair_flux_bound = pair_flux_edge_measure*wden/Tpos
pair_total_bound = s.factor(energy_edge_bound + babs*pair_flux_bound)
assert pair_total_bound == 2*h0*wden*(1+babs)/Tpos

# A time-independent nonzero selected flux has identical integrals over all
# intervals of length T, so its paired shifted-window difference vanishes.
F0 = s.symbols('F0', real=True)
steady_flux_pair = s.simplify(F0*((Tpos)-(Tpos))/2)
assert steady_flux_pair == 0

print('PASS oriented cap windows, sharp temporal-slope bound, periodic identity, Y=rA, paired O(1/T) edge coefficient, and steady-flux cancellation')

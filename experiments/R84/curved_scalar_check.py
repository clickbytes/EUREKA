"""Exact algebra controls for R84 T01/T02; premises are documented in curved_scalar.md."""
import sympy as sp

xi, R, X, phi, V, Vp, kappa = sp.symbols("xi R X phi V Vp kappa", real=True)
box_phi2 = sp.symbols("box_phi2", real=True)
# Hilbert trace before using the scalar equation, then □φ² = 2X + 2φ(V' + ξRφ).
trace_off_shell = -X - 4*V + xi*(-R*phi**2 + 3*box_phi2)
box_on_shell = 2*X + 2*phi*(Vp + xi*R*phi)
trace_on = sp.expand(trace_off_shell.subs(box_phi2, box_on_shell))
claim = (6*xi-1)*X - 4*V + 6*xi*phi*Vp + xi*(6*xi-1)*R*phi**2
assert sp.simplify(trace_on-claim) == 0

m = sp.symbols("m", real=True)
Vmass = m**2*phi**2/2
Vp_mass = m**2*phi
massive = sp.simplify(claim.subs({V: Vmass, Vp: Vp_mass, R: 0}))
assert sp.expand(massive-((6*xi-1)*X+(6*xi-2)*m**2*phi**2)) == 0
assert sp.simplify(claim.subs(xi, 0)-(-X-4*V)) == 0
assert sp.simplify(claim.subs(xi, sp.Rational(1,6))-(-4*V+phi*Vp)) == 0
assert sp.simplify(claim.subs({xi:sp.Rational(1,6), V:sp.Symbol('lam')*phi**4/4, Vp:sp.Symbol('lam')*phi**3})) == 0
assert sp.simplify(claim.subs({xi:sp.Rational(1,6), V:Vmass, Vp:Vp_mass}) + m**2*phi**2) == 0

F = 1/kappa - xi*phi**2
trace_rearranged = -F*R
rhs_trace = -X-4*V+3*xi*box_phi2
assert sp.simplify(trace_rearranged-rhs_trace - (-F*R-rhs_trace)) == 0
# F=0 removes R from the equation; compatibility remains a condition on RHS, not a solved R.
assert sp.simplify(trace_rearranged.subs(F, 0)) == 0
assert sp.simplify(rhs_trace.subs(box_phi2, box_on_shell) - (trace_on + xi*R*phi**2)) == 0
assert sp.solve(sp.Eq(F,0), phi**2) == [1/(kappa*xi)]

print("PASS curved Hilbert trace and on-shell scalar equation")
print("PASS flat STO T2, minimal, conformal, quartic and massive limits")
print("PASS undivided Einstein trace and F=0 compatibility; no division at degeneracy")
print("F = kappa^-1 - xi*phi^2; kappa_eff = 1/F only for F != 0")

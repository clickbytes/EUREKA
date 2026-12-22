"""Exact local-tilt moment identities and central-difference noise constants."""
import sympy as s
h, beta, A0, D, C, K, noise = s.symbols('h beta A0 D C K noise', real=True)
# Taylor coefficients from A(beta)= integral[u(beta)+beta S(beta)/c].
# First coefficient is int[(S_n-x_n u_t)/c]. Integration by parts gives
# boundary x_n S.n minus source x_n q, with q=u_t+div S.
S, xn, ut, q, divS, boundary = s.symbols('S xn ut q divS boundary')
# Pointwise integration-by-parts identity before volume integration.
assert s.expand((S-xn*ut) - (S+xn*divS-xn*(ut+divS))) == 0
# Central difference noise: two ordinate errors bounded by noise produce <=noise/h.
Dhat=(D*h+K*h**3/s.Integer(6)+noise - (-D*h-K*h**3/s.Integer(6)-noise))/(2*h)
assert s.simplify(Dhat-D-K*h**2/s.Integer(6)-noise/h)==0
# Exact linear signal: no truncation error; common additive zero cancels.
assert s.simplify(((A0+D*h)-(A0-D*h))/(2*h)-D)==0
print('PASS source-moment identity, central-difference K h^2/6 and noise eta/h')

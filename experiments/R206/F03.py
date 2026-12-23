"""E-020. Exact cutoffs, absorption barriers, and a moving Hubble sphere."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


G, c, hb, g, M, M0, Mf = sp.symbols("G c hbar g M M0 Mf", positive=True)
loss = -g*hb*c**4/(G**2*M**2)
duration = G**2*(M0**3-M**3)/(3*g*hb*c**4)
planck2 = hb*c/G


def entropy(x):
    return 4*sp.pi*x**2/planck2


phase = (entropy(M0)**2-entropy(M)**2)/(64*sp.pi**2*g)
equal(duration.diff(M)*loss, 1)
equal(phase.diff(M)*loss, M*c**2/hb)
equal(phase.subs(M, M0), 0)
equal(phase.subs({M: 0, g: 1/(15360*sp.pi)})/(2*sp.pi), 1920*M0**4/planck2**2)
for j in (2, 3):
    q = sp.symbols("q", real=True)
    equal((M**(j+1-q)/(j+1-q)).diff(M), M**j/M**q)
    equal(sp.log(M/Mf).diff(M), M**j/M**(j+1))
    equal(sp.integrate(M**(j-1), (M, 0, M0)), M0**j/j)
# Positivity alone permits a nonintegrable reciprocal as M approaches Mf.
x = sp.symbols("x", positive=True)
equal(1/((Mf+x)/Mf-1), Mf/x)
assert sp.limit(-Mf*sp.log(x/Mf), x, 0, dir="+") == sp.oo

K, A, T, H, t = sp.symbols("K A T H t", positive=True)
B = K/A**4
Y = M*T/A
rate = -K/M**2+B*M**2*T**4
equal(rate, K*(Y**4-1)/M**2)
equal(-rate/M**2, K/M**4-B*T**4)
equal((Y.diff(M)*rate-H*T*Y.diff(T)).subs(T, A/M), -H)
zeta = B*M0*T**4/(4*H)
equal((1-zeta*(1-sp.exp(-4*H*t))).diff(t), -B*M0*(T*sp.exp(-H*t))**4)
# At the two candidate times the exponential factors are 1/Y0 and (1-zeta)/Y0.
Y0 = M0*T/A
equal(M0*T/(A*Y0), 1)
equal((M0/(1-zeta))*T*(1-zeta)/(A*Y0), 1)

om, H0, a = sp.symbols("Omega_m H0 a", positive=True)
H2inv = a**3/(H0**2*(om+(1-om)*a**3))
equal(H2inv.subs(a, 0), 0)
equal(H2inv.subs(a, 1), 1/H0**2)
equal(H2inv.diff(a), 3*om*a**2/(H0**2*(om+(1-om)*a**3)**2))
equal(c**3/(6*G*H0**2)/(om*c**3*t/(2*G*H0)), 1/(3*om*H0*t))
print("PASS F03 phase and cycles, cutoff branches, absorption barriers and Hubble boundary")

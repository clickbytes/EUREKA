import sympy as sp

x, t, k = sp.symbols('x t k', positive=True)
tau, kap, T, cv, al, a, b, c, mu = sp.symbols('tau kap T cv al a b c mu', positive=True)
qv, qd, gT = sp.symbols('qv qd gT')

sig = -qv*gT/T**2 - al*qv*qd
sig = sig.subs(qd, (-qv - kap*gT)/tau)
assert sp.simplify(sig.subs(al, tau/(kap*T**2)) - qv**2/(kap*T**2)) == 0
assert sp.simplify(sig - (al/tau*qv**2 + qv*gT*(al*kap/tau - 1/T**2))) == 0
# control: s(e) alone (al=0) has either sign
assert sig.subs({al: 0, qv: 1, gT: 1, T: 1}) < 0 < sig.subs({al: 0, qv: 1, gT: -1, T: 1})

# insulated box: standing wave solves the pair and S falls from its maximum
for tv, D in ((sp.Rational(1, 2), 1), (sp.Rational(1, 8), 1)):  # oscillatory, overdamped (k=1)
    r = sp.symbols('r')
    r1, r2 = sp.solve(tv*r**2 + r + D, r)
    A = (sp.exp(r1*t) - sp.exp(r2*t))/(r1 - r2)
    assert sp.simplify(tv*A.diff(t, 2) + A.diff(t) + D*A) == 0
    assert A.subs(t, 0) == 0 and sp.simplify(A.diff(t).subs(t, 0) - 1) == 0
    S = -cv/(2*T**2)*A**2                      # per unit cos^2 average
    assert sp.simplify(S.subs(t, 0)) == 0 and sp.simplify(S.diff(t).subs(t, 0)) == 0
    assert sp.simplify(S.diff(t, 2).subs(t, 0) + cv/T**2) == 0   # falls from its start

# SLL with extended entropy: coefficients of the independent products
e_x, w = sp.symbols('e_x w')     # w = curl q
sig = qv*(-e_x/(cv*T**2) + (a*qv + b*e_x - c*w)/mu)
poly = sp.Poly(sp.expand(sig), qv, e_x, w)
assert sp.simplify(poly.coeff_monomial(qv*e_x).subs(b, mu/(cv*T**2))) == 0
assert poly.coeff_monomial(qv*w) == -c/mu

# chiral term in a plane produces nothing
q1, q2 = sp.symbols('q1 q2')
assert sp.Matrix([q1, q2]).dot(sp.Matrix([[0, -1], [1, 0]])*sp.Matrix([q1, q2])).expand() == 0

# fluctuation check
kB, V = sp.symbols('kB V', positive=True)
var = kB*kap*T**2/(V*tau)
assert sp.simplify(V/(kB*T**2)*sp.integrate(var*sp.exp(-t/tau), (t, 0, sp.oo)) - kap) == 0
print('F03 PASS')

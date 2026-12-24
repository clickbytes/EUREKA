import sympy as sp

t, s, tau, kap, w = sp.symbols('t s tau kap w', positive=True)
q0 = sp.symbols('q0')
g = lambda u: 1 + 2*u + 3*u**2
q = q0*sp.exp(-t/tau) - kap/tau*sp.integrate(sp.exp(-(t - s)/tau)*g(s), (s, 0, t))
assert sp.simplify(tau*q.diff(t) + q + kap*g(t)) == 0
rhs = sp.exp(-t/tau)*(q0 + kap*g(0)) + kap*sp.integrate(sp.exp(-(t - s)/tau)*(2 + 6*s), (s, 0, t))
assert sp.simplify(q + kap*g(t) - rhs) == 0

# fading memory: exponential weight has m1 = tau^2 ; (1+s)^-2 has no first moment
assert sp.integrate(s*sp.exp(-s/tau), (s, 0, sp.oo)) == tau**2
assert sp.integrate(s/(1 + s)**2, (s, 0, sp.oo)) == sp.oo

# oscillating drive: amplitude and phase
q = -kap*(sp.cos(w*t) + w*tau*sp.sin(w*t))/(1 + w**2*tau**2)
assert sp.simplify(tau*q.diff(t) + q + kap*sp.cos(w*t)) == 0
assert sp.simplify(q.subs({w: 1/tau, t: 0}) + kap/2) == 0      # Fourier would give -kap
assert sp.limit(q.subs(t, 1), w, 0) == -kap

# non-fading memory
assert sp.limit(sp.integrate(1, (s, 0, t)), t, sp.oo) == sp.oo
# state memory gives a first-order term: past rho = rho1 + A exp(-e s)
e_, A, beta = sp.symbols('e_ A beta', positive=True)
h = A*(sp.exp(-e_*s) - 1)
term = -beta*sp.integrate(sp.exp(-s/tau)/tau*h, (s, 0, sp.oo), conds='none')   # beta (h(0) - mean h)
term = sp.simplify(term)
assert sp.limit(term/e_, e_, 0) == beta*A*tau       # = beta tau rho_dot, rho_dot = e A

# no first moment: a lower bound of the term over e diverges
L = 1/e_
I = sp.log(1 + L) + 1/(1 + L) - 1                   # int_0^L s/(1+s)^2 ds
assert sp.simplify(sp.diff(I.subs(e_, 1/t), t) - t/(1 + t)**2) == 0
assert sp.limit(I, e_, 0, '+') == sp.oo
print('F04 PASS')

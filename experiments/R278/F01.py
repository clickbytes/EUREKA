from sympy import symbols, Rational, sqrt, diff, simplify, cos, sin, integrate, pi

w, k, A, a, c, mu, g, V = symbols('w k A a c mu g V', positive=True)

# cycle average for a general (non-relativistic) quadratic action L = al phi_t^2/2 - be phi_x^2/2 - ga phi^2/2
al, be, ga, th, B = symbols('al be ga th B', positive=True)
phi = B*cos(th)
pt, px = -w*diff(phi, th), k*diff(phi, th)
L = al*pt**2/2 - be*px**2/2 - ga*phi**2/2
avg = lambda f: integrate(f, (th, 0, 2*pi))/(2*pi)
E = avg(al*pt*pt - L)
P = avg(-al*pt*px)
J = avg(-al*pt*diff(phi, th))
disp = {ga: al*w**2 - be*k**2}
assert simplify((E - w*J).subs(disp)) == 0 and simplify(P - k*J) == 0

# |phi|^4 plane wave: P = J k but E != J w
w2 = c**2*(k**2 + mu**2 + 2*g*A**2)
J4 = 2*a*w*A**2*V/c**2
E4 = a*V*A**2*(w**2/c**2 + k**2 + mu**2 + g*A**2)
assert simplify((E4 - (J4*w - a*g*A**4*V)).subs(w, sqrt(w2))) == 0
assert simplify((E4 - J4*w).subs(w, sqrt(w2))) != 0  # negative control

# E' = sum w^3 J: ratio k/w^3 differs from k/w
w1, J1 = 2, 1
assert Rational(w1, w1**3*J1) != Rational(w1, w1*J1)

# packets, c = 1: two directions give |P| < E; one direction gives equality
assert sqrt(1 + 1) < 1 + 1 and abs(1 + 1) == 2 and abs(1 - 1) == 0
# massive: P/E = k/w equals group velocity (c = 1)
W = sqrt(k**2 + mu**2)
assert simplify(diff(W, k) - k/W) == 0
print('F01 ok')

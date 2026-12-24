from sympy import symbols, sin, cos, pi, simplify, Rational as R, solve, sqrt, integrate

c, A, k, w, n, ng, E, M, L = symbols('c A k omega n n_g E M L', positive=True)

# mirror: force = flux of K at the node
x, t = symbols('x t')
u = A*sin(k*x - w*t) + A*sin(k*x + w*t)          # u(0,t)=0
assert simplify(u.subs(x, 0)) == 0
T0 = (c**2*u.diff(x)**2/2).subs(x, 0)
F = simplify(integrate(T0.expand(), (t, 0, 2*pi/w))*w/(2*pi))
ui = A*sin(k*x - w*t)
S = simplify(integrate((-c**2*ui.diff(t)*ui.diff(x)).subs(x, 0).expand(), (t, 0, 2*pi/w))*w/(2*pi))
assert simplify(F - c**2*A**2*k**2) == 0
assert simplify(F - 2*(k/w)*S) == 0
assert simplify(F.subs(k, n*w/c)/S.subs(k, n*w/c) - 2*n/c) == 0

# vacuum gap: match u and u' at x=-d
B, C, s, co = symbols('B C s co', real=True)     # s,co = sin,cos(k0 d); C = sin phase
k0 = w/c
C2 = B**2*s**2 + (B*k0*co/(n*k0))**2             # value^2 + (slope/k)^2 = (2A)^2
B2 = 4*A**2/(s**2 + co**2/n**2)
assert simplify(C2.subs(B, sqrt(B2)) - 4*A**2) == 0
Fg = c**2*B2*k0**2/4
Sinc = c**2*A**2*w*(n*w/c)/2
assert simplify((Fg/Sinc).subs({s: 0, co: 1}) - 2*n/c) == 0
assert simplify((Fg/Sinc).subs({s: 1, co: 0}) - 2/(n*c)) == 0     # negative control

# centre of energy
P = E/c
vg = c/ng
pm = solve(E*vg + c**2*symbols('pm') - c**2*P, symbols('pm'))[0]
assert simplify(pm - (E/c)*(1 - 1/ng)) == 0
dX = (pm/M)*(L/vg)
assert simplify(dX - (ng - 1)*E*L/(M*c**2)) == 0

# absorber inside: body + medium = total
assert simplify(E*n/c + E*(1 - n)/c - P) == 0

# no-boost slab: momentum conserved but centre not uniform
K = n*E/c
MV = P - K
drift = E*(c/n) + c**2*MV - c**2*P
assert simplify(drift - E*c*(1/n - n)) == 0
assert drift.subs({n: R(3, 2), E: 1, c: 1}) != 0
assert drift.subs(n, 1) == 0
# tied body: shift-invariant law, but body momentum changes with no wave
R_, y, kp = symbols('R y kappa')
V = kp*(R_ - y)**2/2
assert -V.diff(R_) != 0 and simplify(-V.diff(R_) - V.diff(y)) == 0
assert V.subs(R_, R_ + 1) != V                  # shifting body (and wave) alone changes V

# energy flux equals c^2 times momentum density only for the invariant speed
ux, ut = symbols('u_x u_t')
S = -c**2*ux*ut                                 # flux of the vacuum wave, speed c
g = -ux*ut                                      # its canonical momentum density
assert simplify(S - c**2*g) == 0
gn, Sn = -n**2*ux*ut/c**2, -ux*ut               # the no-boost index-n wave
assert simplify((Sn - c**2*gn).subs(n, R(3, 2))) != 0

# emitted inside: atom -En/c, light Ev_g/c^2, centre gives the medium the rest
pa = -E*n/c
pmi = solve(pa + E*vg/c**2 + symbols('p'), symbols('p'))[0]
assert simplify(pmi - (E/c)*(n - 1/ng)) == 0
assert simplify(pmi.subs({n: 1, ng: 1})) == 0

# resonant absorber, first order in f: group index 1 - f/gamma^2
wv, f, gam = symbols('w f gamma', positive=True)
ren = 1 + f/2*(1 - wv**2)/((1 - wv**2)**2 + gam**2*wv**2)
ngr = simplify((wv*ren).diff(wv).subs(wv, 1))
assert simplify(ngr - (1 - f/gam**2)) == 0
assert ngr.subs(f, 2*gam**2) == -1
print('F02 ok')

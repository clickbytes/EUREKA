import sympy as sp

t = sp.symbols('t', positive=True)

def amp(tau, D):  # k=1, f(0)=1, f'(0)=0
    f = sp.Function('f')
    return sp.dsolve(tau*f(t).diff(t, 2) + f(t).diff(t) + D*f(t), f(t),
                     ics={f(0): 1, f(t).diff(t).subs(t, 0): 0}).rhs

f = amp(1, 1)        # 4 tau D = 4 > 1
assert sp.N(f.subs(t, 3)) < 0
f = amp(sp.Rational(1, 8), 1)  # 4 tau D = 1/2 < 1
r = sp.symbols('r')
r1, r2 = sp.solve(sp.Rational(1, 8)*r**2 + r + 1, r)
assert r1 < 0 and r2 < 0
assert all(sp.N(f.subs(t, u)) > 0 for u in (1, 3, 10))
# control: diffusion keeps its sign, and at 4 tau D = 1/2 no zero appears
assert sp.N(sp.exp(-3)) > 0
# free flight also changes sign
assert sp.N(sp.sin(4)/4) < 0
# two-velocity model
x, v, tau = sp.symbols('x v tau', positive=True)
R, L = sp.Function('R')(x, t), sp.Function('L')(x, t)
Rt = -v*R.diff(x) - (R - L)/(2*tau)
Lt = v*L.diff(x) + (R - L)/(2*tau)
n, J = R + L, v*(R - L)
assert sp.simplify(Rt + Lt + J.diff(x)) == 0
assert sp.expand(tau*v*(Rt - Lt) + J + tau*v**2*n.diff(x)) == 0
assert sp.expand(tau*v*(Rt - Lt) + J + 2*tau*v**2*n.diff(x)) != 0   # control: wrong D
print('F05 PASS')

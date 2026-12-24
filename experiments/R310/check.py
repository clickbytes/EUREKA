"""R310: exact checks. No simulation, no fit."""
import pathlib, runpy
import sympy as s
ROOT = pathlib.Path(__file__).resolve().parents[2]
g = runpy.run_path(str(ROOT/'experiments/R307/check.py'))   # prints nothing (its main guard)
R = s.Rational; fp = s.Symbol('fp'); one = g['one']; rows = g['rows']
a = R(2, 9)+R(7, 9)*fp                    # d ln m_body / d ln v, G and M fixed
# F01: every row is b*(1) + c*(2/9) + ... ; blind rows stay blind
assert all(one(r[2], r[3]) == 0 for r in g['blind'])
# F02: orbit, Planck units. J = m r^2/T and m r/T^2 = G m Msrc/r^2
lr, lT = s.symbols('lr lT')
sol = s.solve([a+2*lr-lT, (a+lr-2*lT)-(2*a-2*lr)], [lr, lT], dict=True)
lr, lT = sol[0][lr], sol[0][lT]
assert s.expand(lr+3*a) == 0 and s.expand(lT+5*a) == 0
# clocks, Planck units (frequency): electronic m_e; Cs hyperfine m_e^2/m_p (g-factor symbol kg)
kg = s.Symbol('kg')
nu_el, nu_cs = 1, 2-a+kg
assert s.expand(nu_cs-nu_el-(R(7, 9)*(1-fp)+kg)) == 0
def in_units(nu):                          # (radius, period, h=r^2/T) with rod = c * tick
    r, T = s.expand(lr+nu), s.expand(lT+nu)
    return r, T, s.expand(2*r-T)
r_el, T_el, h_el = in_units(nu_el)
assert s.expand(r_el-(1-7*fp)/3) == 0 and s.expand(T_el+(1+35*fp)/9) == 0
assert s.expand(h_el-R(7, 9)*(1-fp)) == 0   # h = r^2/T is not constant: J/m_inertial drifts
r_cs, T_cs, h_cs = in_units(nu_cs.subs(kg, 0))
assert s.expand(r_cs-(10-28*fp)/9) == 0 and s.expand(T_cs-(6-42*fp)/9) == 0
assert s.expand(h_cs-R(14, 9)*(1-fp)) == 0
# with the caesium g-factor response kept
r_k, T_k, _ = in_units(nu_cs)
assert s.expand(-T_k/2+(1-7*fp)/3+kg/2) == 0 and s.expand(-r_k+(10-28*fp)/9+kg) == 0
G_range = -r_cs                              # radius fit, r ~ 1/G
G_force_cs = s.expand(a+nu_cs.subs(kg, 0))   # G Msrc in c * caesium tick
assert G_force_cs == 2
# apparent Gdot/G in a constant-mass model: r ~ 1/G, P ~ 1/G^2 at fixed h
G_el, G_cs, G_force = -T_el/2, -T_cs/2, s.expand(a+1)
assert s.expand(G_el-(1+35*fp)/18) == 0 and s.expand(G_cs+(1-7*fp)/3) == 0
assert s.expand(G_force-(11+7*fp)/9) == 0
# negative control: one constant-G parameter cannot fit both radius and period
x = s.Symbol('x')
assert s.solve([-x-r_el.subs(fp, R(93, 1000)), -2*x-T_el.subs(fp, R(93, 1000))], x) == []
# F03
alpha = R(72973525693, 10**13)
coef = 43*alpha/(54*s.pi)
assert abs(float(coef)-1.850e-3) < 2e-6
f = R(93, 1000)
ratio = -coef/(R(7, 9)*(1-f))
assert s.simplify(ratio+43*alpha/(42*s.pi*(1-f))) == 0
th_q, th_a = -11900*R(7, 9), -8200*coef
assert abs(float(th_a/(th_q+th_a))-0.00164) < 5e-5
# F04: freeze-out. Q = q-e, share u = q/(q-e); T_f ~ (v^4 M)^(1/3)
u = s.Symbol('u')
dQ = u*1+(1-u)*R(2, 9)
assert s.expand(dQ-R(4, 3)-(7*u-10)/9) == 0      # same as card D8-04
bmw = R(252, 100)/(R(252, 100)-1)
assert (7*bmw-10)/9 > 0                          # n/p falls
n = s.Symbol('n', positive=True)                 # n = dln(phase space)/dln(Q/m_e) > 0
dtau = 4-5*1-n*(dQ.subs(u, bmw)-1)
assert dtau.is_negative
# same direction if the deuteron binding follows Lambda (kd = 0): t_D/tau still rises
assert (-R(4, 9)-dtau).subs(n, 0).is_positive and (-R(4, 9)-dtau).diff(n) > 0
# F02/F03 ceilings (per year)
X = R(9, 7)*R(11, 10**17)                        # |dln v/dt|
val = lambda e: abs(float(e.subs(fp, f)*X))
llr = 5.0e-15+2*9.6e-15; psr = 0.1e-12+2*0.9e-12
adot = (1.8+2*2.5)*1e-19                      # Filzinger et al. 2023
near = lambda x, y, tol=0.02: abs(x/y-1) < tol
assert near(val(G_cs), 1.645e-17) and near(val(G_el), 3.343e-17)
assert near(val(G_range), 1.162e-16) and near(val(G_force), 1.831e-16)
assert near(val(G_force_cs), 2.828e-16)
assert near(llr/val(G_cs), 1471) and near(llr/val(G_range), 208)
assert near(llr/val(G_force), 132) and near(llr/val(G_force_cs), 85.6)
assert near(psr/val(G_cs), 1.155e5)
assert max(val(e) for e in (G_cs, G_el, G_range, G_force, G_force_cs)) < llr
alpha_ceiling = float(coef*X)
assert near(alpha_ceiling, 2.616e-19) and near(adot/alpha_ceiling, 2.60)
if __name__ == '__main__':
    import sys
    if '-v' in sys.argv:
        for k, e in (('Gcs', G_cs), ('Grange', G_range), ('Gel', G_el), ('Gforce', G_force), ('Gforce_cs', G_force_cs)):
            print(k, float(e.subs(fp, f)), val(e), llr/val(e), psr/val(e))
        print('X', float(X), 'alpha', float(coef*X), adot/float(coef*X), 'ratio', float(ratio))
        print('rows', len(rows), 'blind', len(g['blind']), 'v/L', len(g['only']), 'M', len(g['grav']))
    print('PASS R310')

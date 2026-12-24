"""F03: circular and Keplerian binaries."""
import sympy as sp
t = sp.Symbol("t", real=True)
G, c, mu, M, a, w = sp.symbols("G c mu M a omega", positive=True)
r = sp.Matrix([a*sp.cos(w*t), a*sp.sin(w*t), 0])
Q = mu*(r*r.T - sp.eye(3)*(r.T*r)[0]/3)
Q3 = Q.diff(t, 3)
q2 = sp.simplify(sum(e**2 for e in Q3))
assert sp.simplify(q2 - 32*mu**2*a**4*w**6) == 0
P = (G*q2/(5*c**5)).subs(w, sp.sqrt(G*M/a**3))
assert sp.simplify(P - 32*G**4*mu**2*M**3/(5*c**5*a**5)) == 0
E = -G*mu*M/(2*a)
adot = -P/sp.diff(E, a)
assert sp.simplify(adot + 64*G**3*mu*M**2/(5*c**5*a**3)) == 0
wa = sp.sqrt(G*M/a**3)
wdot = sp.diff(wa, a)*adot
assert sp.simplify(wdot/wa - sp.Rational(96, 5)*G**3*mu*M**2/(c**5*a**4)) == 0
# chirp mass form, f = omega/pi
f = sp.Symbol("f", positive=True)
aw = (G*M/(sp.pi*f)**2)**sp.Rational(1, 3)
Mc = mu**sp.Rational(3, 5)*M**sp.Rational(2, 5)
fdot = (wdot/sp.pi).subs(a, aw)
target = sp.Rational(96, 5)*sp.pi**sp.Rational(8, 3)*(G*Mc/c**3)**sp.Rational(5, 3)*f**sp.Rational(11, 3)
assert sp.simplify(sp.powsimp(sp.expand_power_base(fdot/target, force=True), force=True) - 1) == 0
# redshift: f -> f/(1+z), fdot -> fdot/(1+z)^2, Mc -> (1+z) Mc
q = sp.Symbol("q", positive=True)          # q = 1+z
K, m = sp.symbols("K m", positive=True)
law = lambda f, m: K*m**sp.Rational(5, 3)*f**sp.Rational(11, 3)
assert sp.simplify(sp.powsimp(sp.expand_power_base(law(f/q, q*m)/(law(f, m)/q**2), force=True), force=True)) == 1
# negative control: a wrong exponent is not the chirp law
assert sp.simplify(sp.powsimp(sp.expand_power_base(fdot/(target*f), force=True), force=True) - 1) != 0
# merger time
tau = 5*c**5*a**4/(256*G**3*mu*M**2)
assert sp.simplify(sp.diff(tau, a)*adot + 1) == 0

# eccentric orbit: exact orbit average
psi = sp.Symbol("psi", real=True)
e, p = sp.symbols("e p", positive=True)
SN, CS = sp.Symbol("sn"), sp.Symbol("cs")
rr = p/(1 + e*CS)
x_ = [rr*CS, rr*SN, 0]
vk = sp.sqrt(G*M/p)
v_ = [-vk*SN, vk*(e + CS), 0]
rdot = vk*e*SN
psidot = sp.sqrt(G*M*p)/rr**2
# third derivative of x_i x_j along the Kepler orbit (uses a = -G M x / r^3)
def third_(i, j):
    return -4*G*M*(x_[i]*v_[j] + v_[i]*x_[j])/rr**3 + 6*G*M*rdot*x_[i]*x_[j]/rr**4
trace3 = sp.simplify(sum(third_(i, i) for i in range(2)))
third = [mu*(third_(i, j) - (trace3/3 if i == j else 0)) for i, j in [(0, 0), (1, 1), (0, 1)]]
third.append(mu*(-trace3/3))                       # zz component
total = third[0]**2 + third[1]**2 + 2*third[2]**2 + third[3]**2
tt = sp.Symbol("tt")
ps = sp.Function("ps")(tt)
rf = p/(1 + e*sp.cos(ps))
rule = sp.sqrt(G*M*p)/rf**2
dt = lambda g: sp.diff(g, tt).subs(sp.Derivative(ps, tt), rule)
direct = dt(dt(dt(rf*sp.cos(ps)*rf*sp.sin(ps))))
closed = third_(0, 1).subs({SN: sp.sin(ps), CS: sp.cos(ps)})
for val in [sp.Rational(1, 3), 2]:
    num_ = (direct - closed).subs(ps, val).subs({G: 1, M: 1, p: 1, e: sp.Rational(1, 2)})
    assert abs(sp.N(num_, 30)) < 1e-25
# time average = int (dpsi/psidot) total / period
num, den = sp.fraction(sp.cancel(sp.together(total/psidot)))
assert not den.has(SN, CS)
num = sp.Poly(sp.expand(num), SN, CS)
def trig(a_, b_):                            # int_0^2pi sin^a cos^b
    if a_ % 2 or b_ % 2:
        return 0
    return 2*sp.pi*sp.factorial2(a_-1 if a_ else 1)*sp.factorial2(b_-1 if b_ else 1)/sp.factorial2(a_+b_ if a_+b_ else 1)
integral = sum(cf*trig(*pw) for pw, cf in num.terms())/den
ax = p/(1 - e**2)
period = 2*sp.pi*sp.sqrt(ax**3/(G*M))
Pe = sp.simplify((G/(5*c**5))*(integral/period))
F = (1 + sp.Rational(73, 24)*e**2 + sp.Rational(37, 96)*e**4)/(1 - e**2)**sp.Rational(7, 2)
circ = 32*G**4*mu**2*M**3/(5*c**5*ax**5)
ratio = sp.simplify(Pe/circ/F)
for ev, pv in [(sp.Rational(3, 5), 2), (sp.Rational(1, 3), 7), (sp.Rational(5, 13), 1)]:
    assert sp.simplify(ratio.subs({e: ev, p: pv}) - 1) == 0
# symbolic in e (units G = M = mu = c = p = 1)
q_ = (Pe/circ/F).subs({G: 1, M: 1, mu: 1, c: 1, p: 1})
assert sp.factor(sp.simplify(q_**2)) == 1          # positive ratio, so it equals 1

# Hulse-Taylor arithmetic with published masses, period and eccentricity
Ts = 4.925490947e-6
m1, m2, Pb, ev = 1.438, 1.390, 0.322997448918*86400, 0.6171340
pbdot = -(192*float(sp.pi)/5)*Ts**(5/3)*m1*m2*(m1+m2)**(-1/3)*(Pb/(2*float(sp.pi)))**(-5/3)*float(F.subs(e, ev))
assert abs(pbdot/-2.40263e-12 - 1) < 3e-3
assert abs(pbdot/F.subs(e, ev)/-2.40263e-12 - 1) > 0.9      # control: circular formula fails
print("PASS F03")

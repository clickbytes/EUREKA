"""Exact controls distinguishing instrument seconds from radar seconds."""
import sympy as sp

t = sp.symbols("t", real=True)
T, M, S, Q, D, L, R, lam, freq, eps = sp.symbols(
    "T M S Q D L R lam freq eps", positive=True)
sigma = sp.Function("sigma")(t)
G = sp.Function("G")
v = sp.symbols("v", real=True)
first = sp.diff(G(v), v).subs(v, sigma)
second = sp.diff(G(v), v, 2).subs(v, sigma)
assert sp.simplify(sp.diff(G(sigma), t, 2)-second*sp.diff(sigma, t)**2
                   - first*sp.diff(sigma, t, 2)) == 0
assert sp.simplify((M/lam**2)*(lam*Q)**2 + (S/lam)*(lam*D)-(M*Q**2+S*D)) == 0
assert sp.simplify(S*Q*(R*L+L*R)/(L+R) - 2*S*Q*L*R/(L+R)) == 0
wobble = t + eps*sp.sin(freq*t)/freq
assert sp.diff(wobble, t, 2) == -eps*freq*sp.sin(freq*t)
age = t + t**2/(4*T)
assert sp.simplify(age.subs(t, 0)-(age.subs(t, -T)+age.subs(t, T))/2 + T/4) == 0
assert sp.diff(age, t).subs(t, -T) == sp.Rational(1, 2)
assert sp.diff(age, t).subs(t, T) == sp.Rational(3, 2)
b1, d = sp.symbols("b1 d", positive=True)
speed = b1*sp.sin(sp.pi*t/(2*T))**2
age2 = 2*t-d*T*speed/b1
assert sp.simplify(sp.diff(age2, t)-2+d*sp.pi*sp.sin(sp.pi*t/T)/2) == 0
assert sp.simplify(d*speed/b1+age2/T-2*t/T) == 0
assert age2.subs(t, 0) == 0
assert sp.simplify(age2.subs(t, T)-T*(2-d)) == 0
assert age2.subs(t, 2*T) == 4*T
reading = -T*sp.log(1-t/T)
assert sp.simplify(sp.diff(reading, t)-sp.exp(reading/T)) == 0
assert sp.simplify(sp.diff(reading/T, t, 2)-1/(T-t)**2) == 0
assert sp.limit(sp.diff(reading, t), t, T, dir="-") == sp.oo
values = [(reading/T).subs(t, point) for point in (0, T/4, T/2)]
assert sp.simplify(sp.exp(2*values[1]-values[2])) == sp.Rational(8, 9)
fraction = values[1]/values[2]
assert sp.simplify(values[1]-fraction*values[2]) == 0
print("R390 chain rule, units, affine intrinsic drift, two clocks, feedback obstruction PASS")

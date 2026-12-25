"""R377 exact event and uncertainty design, no measured data."""
import sympy as sp

L, R, M, eps = sp.symbols("L R M eps", positive=True)
a, b, delta, gain, speed = sp.symbols("a b delta gain speed", real=True)
wl, wr = R/(L+R), L/(L+R)
assert sp.simplify(wl+wr) == 1
assert sp.simplify(-L*wl+R*wr) == 0
assert sp.simplify(gain/(1-speed)/((1+speed)/gain) - gain**2/(1-speed**2)) == 0
for sign in [-1, 1]:
    def drift(t):
        return a+b*t+sign*M*t*t/2
    measured = drift(0)+delta-sign*eps-wl*(drift(-L)+sign*eps)-wr*(drift(R)+sign*eps)
    assert sp.simplify(measured-delta+sign*(M*L*R/2+2*eps)) == 0
assert 2**2*54 == 6**3
assert sp.Rational(15,2)**2 < 2*54
assert sp.Rational(1,10)*1*2/2 + 2*sp.Rational(1,100) == sp.Rational(3,25)
time = sp.symbols("t")
readings = sp.symbols("r:3")
fit = sp.interpolate(list(zip((0,1,3), readings)), time)
assert [fit.subs(time, t) for t in (0,1,3)] == list(readings)
print("PASS R377 interval slopes, irregular interpolation, both sharp endpoints, free drift")

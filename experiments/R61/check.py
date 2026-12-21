"""Dimensionless speeds. A sampled direction sign is separate from speed."""
import math
import sys
import mpmath as mp
import sympy as s

mp.mp.dps = 60
x, q, b = s.symbols('x q b', positive=True)
h = s.sqrt(1-x*x)
assert s.simplify(h.diff(x, 2) + h**-3) == 0
assert s.simplify(h.diff(x, 3) + 3*x*h**-5) == 0
assert s.simplify((q*h.subs(x, 1/q))**2-(q*q-1)) == 0
assert s.simplify((1-h.subs(x,b))*(1+h.subs(x,b))-b*b) == 0

def validate(distance, duration, cap):
    if not (duration > 0 and 0 < cap < 1 and 0 <= distance <= duration*cap):
        raise ValueError("outside trip domain")

for args in [(-1,1,.5), (.7,1,.5), (0,0,.5), (0,1,1), (0,1,0)]:
    try:
        validate(*args)
    except ValueError:
        continue
    raise AssertionError(args)

def rate(speed):
    if not 0 <= speed < 1:
        raise ValueError("invalid speed")
    return math.sqrt((1-speed)*(1+speed))

try:
    rate(-.1)
except ValueError:
    pass
else:
    raise AssertionError("negative speed")

def path_time(segments):
    terms = []
    for duration, signed in segments:
        speed = abs(signed)
        if speed == 0:
            terms.append(duration)
        else:
            pace = 1/speed
            gap = (1-speed)/speed
            terms.append(duration*speed*math.sqrt(gap*(pace+1)))
    return math.fsum(terms)

def reference(segments):
    return sum(mp.mpf(dt)*mp.sqrt(1-mp.mpf(v)**2) for dt, v in segments)

cases = {
    'A': [(1,.5)], 'B': [(.5,.1),(.5,.9)],
    'stop': [(.5,0),(.5,.8)], 'turn': [(.5,.5),(.5,-.5)],
    'zero': [(1,0)], 'cap': [(1,.9)], 'slow': [(1,1e-8)],
    'fast': [(1,1-1e-12)],
    'M': [(.5,.2),(.5,.6)], 'N': [(.125,0),(.75,.4),(.125,.8)]
}
print(sys.version.split()[0], 'SymPy', s.__version__, 'mpmath', mp.__version__)
print('PASS symbolic and invalid inputs')
for power in (1, 2):
    moments = [sum(s.Rational(str(t))*s.Rational(str(v))**power for t,v in cases[k])
               for k in ('M','N')]
    assert moments[0] == moments[1]
    print('moment', power, moments[0])
assert abs(reference(cases['M'])-reference(cases['N'])) > .0001
print('days', float((reference(cases['A'])-reference(cases['B']))*365.25))
for name, target in [('A',.8660254037844386),('B',.7154386657303436)]:
    assert abs(reference(cases[name])-target) < 1e-12

def smooth(t):
    return .5-.4*math.cos(math.pi*t)

smooth_ref = mp.quad(lambda t: mp.sqrt(1-(mp.mpf('.5')-mp.mpf('.4')*mp.cos(mp.pi*t))**2), [0,1])
def spatial_midpoints(count):
    # Invert s(t) at equal path increments, independently of time panels.
    for i in range(count):
        goal = .5*(i+.5)/count
        left, right = 0., 1.
        for _ in range(55):
            t = (left+right)/2
            if .5*t-.4*math.sin(math.pi*t)/math.pi < goal:
                left = t
            else:
                right = t
        yield .5/count/smooth(t), smooth(t)

print('case panels dt_max tau abs_error rel_error path_abs_error path_rel_error D')
for key in [*cases, 'smooth']:
    segments = cases.get(key, [(1,0)])
    target = smooth_ref if key == 'smooth' else reference(segments)
    for count in (64, 256, 1024, 4096):
        cells = [(dt/count, smooth((i+.5)/count) if key == 'smooth' else v)
                 for dt,v in segments for i in range(count)]
        value = math.fsum(dt*rate(abs(v)) for dt,v in cells)
        distance = math.fsum(dt*abs(v) for dt,v in cells)
        cap = max(.9, max(abs(v) for dt,v in cells))
        validate(distance, 1, cap)
        lower = 1-distance*cap/(1+rate(cap))
        assert lower-1e-14 <= value <= rate(distance)+1e-14
        err = float(abs(value-target))
        rel = float(err/target)
        path = spatial_midpoints(count) if key == "smooth" else cells
        path_err = float(abs(path_time(path)-target))
        print(key, count, max(dt for dt,v in cells), value, err, rel, path_err, float(path_err/target), distance)
    assert max(err,path_err) < 1e-7 and max(rel,path_err/target) < 1e-6
print('PASS quadrature')

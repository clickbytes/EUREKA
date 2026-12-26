"""R517. Algebraic controls for signed two-source slopes, no network or data fetch."""
import sympy as s

C, k, M = s.symbols('C k M', positive=True)
a, b, mu = s.symbols('a b mu', real=True)
p, t = s.symbols('p t', real=True)
A, B, y0 = s.symbols('A B y0', real=True)
u0, u1, u2 = s.symbols('u0 u1 u2', nonnegative=True)
df = s.Symbol('df', nonzero=True)
u = C*p**2/(2*M**2)
eta = 2*df*(mu+a)*(C*p/M)**2
assert s.simplify(eta/(4*df)-(mu+a)*C*u) == 0


def source(f, bias, field):
    return bias + (mu+f)*C*field


def contrast(field):
    return s.expand(source(a,A,field)-source(b,B,field))


def clock(field):
    return y0+k*field


def delta(f):
    return f(u1)-f(u0)


sa = s.cancel(k*delta(lambda x: source(a,A,x))/delta(clock))
sb = s.cancel(k*delta(lambda x: source(b,B,x))/delta(clock))
assert s.cancel((sa-sb)/(a-b)-C) == 0
assert s.cancel((a*sb-b*sa)/(sa-sb)-mu) == 0
assert s.cancel(k*delta(contrast)/((a-b)*delta(clock))-C) == 0
print('PASS O1-O2 normalization, biases, coupling and common charge')

rows = s.Matrix([[1, clock(w), contrast(w)] for w in (u0,u1,u2)])
assert s.expand(rows.det()) == 0
rows[2,2] += t
assert s.expand(rows.det()-k*t*(u1-u0)) == 0
assert s.expand(delta(contrast).subs(a,b)) == 0
assert s.expand(delta(contrast).subs(u1,u0)) == 0
# A common change in both sources at the third epoch evades contrast alone.
for f, bias in ((a,A),(b,B)):
    mat = s.Matrix([[1, clock(w), source(f,bias,w)] for w in (u0,u1,u2)])
    assert s.expand(mat.det()) == 0
    mat[2,2] += t
    assert s.expand(mat.det()-t*k*(u1-u0)) == 0
# Unknown multiplicative response shared by both accelerometers.
gain, factor = s.symbols('gain factor', positive=True)
assert s.simplify(gain*delta(contrast)-gain/factor*delta(contrast).subs(C,C*factor)) == 0
print('PASS O3 zero branches, determinant, common-bias and gain witnesses')

R = s.Rational


def slopes(z, y, ez, ey):
    """Oriented positive clock difference away from zero, numerator may change sign."""
    assert min(ez,ey) >= 0 and y > ey
    corners = [(z+i*ez)/(y+j*ey) for i in (-1,1) for j in (-1,1)]
    return min(corners), max(corners)


assert slopes(4,2,R(1,2),R(1,4)) == (R(14,9),R(18,7))
assert slopes(0,2,R(1,2),R(1,4)) == (-R(2,7),R(2,7))
assert slopes(1,2,R(1),R(1)) == (0,2)
print('PASS O4 exact signed intervals')


def charge(mass, Z):
    return (.093-.036*mass**(-1/3)-.020*((mass-2*Z)/mass)**2
            -1.4e-4*Z*(Z-1)/mass**(4/3)+.0017*(mass-2*Z)/mass+5.5e-4*Z/mass)


h0 = 67.4/977.8e9
du = 3*h0**2*.315*.0085*10**2
de, ds = .00283, charge(9,4)-charge(27,13)
print('O5 node du, signed solar contrast factor', du, ds)
for c in [0,2/7]:
    earth, sun = 4*de*(c+.081)*du, 4*ds*(c+.053)*du
    assert abs(earth/(4*de)-sun/(4*ds)-.028*du) < 1e-35
    print('c, Earth delta eta, Sun delta eta, limit/absolute change',
          c, earth, sun, 2.5e-12*de/abs(earth), 2.1e-13/abs(sun))
print('normalized source difference change', .028*du)
print('PASS R517')

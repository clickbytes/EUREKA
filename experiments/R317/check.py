"""R317: recompute every derived limit. Inputs are pinned in sources.md."""
from math import sqrt, log, exp

# Cosmology used only to turn z into time (standard result, source not opened)
H0 = 67.4/3.0857e19*3.156e7          # per year
Om, Or = 0.315, 9.1e-5
OL = 1-Om-Or
def H(z): return H0*sqrt(Om*(1+z)**3+Or*(1+z)**4+OL)
def lookback(z, n=4000):             # years; midpoint rule in ln(1+z)
    h = log(1+z)/n
    return sum(h/H(exp((i+.5)*h)-1) for i in range(n))
def z_of(t):
    a, b = 0.0, 2.0
    for _ in range(60):
        m = (a+b)/2
        a, b = (m, b) if lookback(m, 800) < t else (a, m)
    return m

# rows: name, z used (lowest z of the row), bound on |u|, sigma, conditional
CLOCK = 1.04e-16                     # per year, 2 sigma (R316)
ZOKLO = z_of(1.8e9)
ROWS = {
 'Oklo':     (ZOKLO, 4e-9,   2, True),
 'methanol': (0.886, 4.2e-7, 2, False),
 '21 cm':    (1.36,  3.2e-6, 2, True),
 'H2':       (2.0,   5.3e-6, 3, False),
 'CMB':      (1090,  1.9e-2, 2, True),
 'helium':   (4e8,   7e-3,   2, True),
}

# helium (R315 review). S = d ln Yp / d u
dY = log(0.2458/0.2467)
sY = sqrt((0.0013/0.2458)**2+(0.0002/0.2467)**2)
def S(kd, linked=False): return -1.81+0.68*kd+(0.36*4/7 if linked else 0)
def he_range(kd, linked=False):
    s = S(kd, linked)
    return tuple(sorted(((dY-2*sY)/s, (dY+2*sY)/s)))

TAU = {k: (1.8e9 if k == 'Oklo' else lookback(v[0])) for k, v in ROWS.items()}
def best(d, drop=()):
    k = min((k for k in d if k not in drop), key=d.get)
    return k, d[k]

# H1 constant rate, per year
rate = {k: ROWS[k][1]/TAU[k] for k in ROWS}; rate['clocks'] = CLOCK
# H4 u = A ln a
power = {k: ROWS[k][1]/log(1+ROWS[k][0]) for k in ROWS}; power['clocks'] = CLOCK/H0

# H3 step at zs: rows with z > zs apply
def step(zs, drop=()):
    return best({k: v[1] for k, v in ROWS.items() if v[0] > zs}, drop)

# H2 frozen until z_on, then amplitude ~ a^p (p=3/2 linear, 3 quadratic); m = 1.5 H(z_on)
def frozen(z_on, p, drop=()):
    d = {k: v[1]*max(1.0, ((1+z_on)/(1+v[0]))**p) for k, v in ROWS.items()}
    d['clocks'] = CLOCK*(1+z_on)**p/(1.5*H(z_on))
    return best(d, drop)

if __name__ == '__main__':
    assert abs(ZOKLO-0.14) < 0.02
    print('z Oklo', round(ZOKLO, 3), 'H0/yr %.3g' % H0)
    print('lookback Gyr', {k: round(v/1e9, 2) for k, v in TAU.items()})
    # helium
    assert abs(S(-4)+4.53) < 1e-9
    for linked in (False, True):
        env = [he_range(kd, linked) for kd in (-0.41, -0.86, -2.67, -5, -13)]
        print('helium linked' if linked else 'helium', 'S(-0.41)=%.2f' % S(-0.41, linked),
              'envelope %.2g %.2g' % (min(e[0] for e in env), max(e[1] for e in env)))
    lo, hi = he_range(-0.41)
    assert abs(lo+3.5e-3) < 2e-4 and abs(hi-7e-3) < 2e-4
    print('k_d=-0.86 range %.2g %.2g' % he_range(-0.86))
    # constant rate and power law
    for name, d in (('rate', rate), ('power A', power)):
        print(name, {k: '%.2g' % v for k, v in d.items()})
        print(' strongest', best(d), 'without Oklo', best(d, ('Oklo',)))
        assert best(d)[0] == 'Oklo' and best(d, ('Oklo',))[0] == 'methanol'
    for zs in (0.05, 0.5, 1.0, 1.5, 3, 10, 500, 2000, 1e9):
        r = [k for k, v in ROWS.items() if v[0] > zs]
        print('step', zs, step(zs) if r else 'no row')
    for p in (1.5, 3):
        for z in (10, 30, 70, 100, 300, 1100, 1e4, 1e6):
            k, v = frozen(z, p); print('frozen p', p, 'z_on', z, k, '%.2g' % v)
    # linear: clock ceiling is flat in the matter era
    lin = CLOCK/(1.5*H0*sqrt(Om)); print('linear clock ceiling %.2g' % lin)
    assert abs(frozen(500, 1.5)[1]/lin-1) < 0.15
    # crossover z_on where the quadratic clock condition meets delta (full H, bisection)
    def root(d):
        lo, hi = 10.0, 1e4
        for _ in range(80):
            m = (lo+hi)/2
            lo, hi = (m, hi) if CLOCK*(1+m)**3/(1.5*H(m)) < d else (lo, m)
        return lo, 1.5*H(lo)*6.582e-16/3.156e7
    for d, zx, mx in ((7e-3, 253, 5.1e-30), (1e-2, 323, 7.4e-30), (3.5e-3, 158, 2.47e-30)):
        z, m = root(d)
        print('quad: delta %.2g needs z_on >= %.0f, m >= %.3g eV' % (d, z, m))
        assert abs(z-zx) < 1.5 and abs(m/mx-1) < 0.02
    # step table
    for zs, k, v in ((0.05,'Oklo',4e-9), (0.5,'methanol',4.2e-7), (1.0,'21 cm',3.2e-6),
                     (1.5,'H2',5.3e-6), (3,'helium',7e-3), (500,'helium',7e-3), (2000,'helium',7e-3)):
        assert step(zs) == (k, v)
    assert step(0.05, ('Oklo',)) == ('methanol', 4.2e-7)
    assert not [k for k, v in ROWS.items() if v[0] > 1e9]
    # step table without a helium row (positive k_d)
    assert step(3, ('helium',)) == ('CMB', 1.9e-2)
    # frozen histories without Oklo
    for p, z, k in ((1.5,10,'clocks'), (1.5,1100,'clocks'), (3,10,'clocks'), (3,200,'clocks')):
        assert frozen(z, p, ('Oklo',))[0] == k
    print('without Oklo at z_on=10: linear %.2g quadratic %.2g' % (frozen(10,1.5,('Oklo',))[1], frozen(10,3,('Oklo',))[1]))
    assert abs(frozen(10,3,('Oklo',))[1]/6.5e-5-1) < 0.02
    # today's offset A(0) against later rows: worst phase |u| = A(z) + A(0)
    for k, f in (('Oklo',1.8), ('methanol',1.4)):
        assert abs(1+(1+ROWS[k][0])**-1.5-f) < 0.05
    # link d ln Lambda = (2/9) d ln v
    assert abs((2/9)/(7/9)-2/7) < 1e-12
    # Negative control: a constant rate at the clock bound must break the methanol and Oklo rows
    assert CLOCK*TAU['methanol'] > ROWS['methanol'][1] and CLOCK*TAU['Oklo'] > ROWS['Oklo'][1]
    print('PASS R317')

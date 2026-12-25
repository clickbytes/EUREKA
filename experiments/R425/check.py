"""R425 controls: freedom of omega/N, speed-limit ladder, counterexamples. Exact or plain arithmetic."""
import cmath, math, random
import sympy as s

# F01: R421 device, hbar = c = 1
R, N, C, sig, w, W, f, x0 = s.symbols("R N C sigma omega W f x0", positive=True)
V = 4*s.pi*R**3/3
A = (N/(4*C*V))**s.Rational(1, 3)
a = s.powsimp(s.expand_power_base(3*C*A**4*V*R, force=True), force=True)
assert R not in a.free_symbols
aa = s.symbols("a", positive=True)
R0 = (aa/(8*s.pi*sig))**s.Rational(1, 3)
assert s.simplify(s.diff(aa/R + 4*s.pi*sig*R**2, R).subs(R, R0)) == 0
E = (aa/R0 + 4*s.pi*sig*R0**2).subs(aa, a)
A0 = A.subs(R, R0.subs(aa, a))
vals = {N: 7, C: 3, sig: 5}
assert abs(float((E/(N*A0)).subs(vals)) - 9/8) < 1e-12
for sym, power in ((N, s.Rational(8, 9)), (C, -s.Rational(2, 9)), (sig, s.Rational(1, 3))):
    got = float((s.diff(E, sym)*sym/E).subs(vals))
    assert abs(got - float(power)) < 1e-12
ratio = w*A0*x0/(E*x0)                       # oscillator radians per trace radian
assert abs(float((ratio*N/w).subs(vals)) - 8/9) < 1e-12
q = s.sqrt(2*(W - f))/w                      # amplitude at fixed weight: omega free, E unchanged
assert s.simplify(f + w**2*q**2/2 - W) == 0
assert s.limit((W - f)/w, w, s.oo) == 0      # number of quanta falls below one

# F04: Margolus-Levitin inequality used in the proof
assert all(math.cos(x) >= 1 - 2/math.pi*(x + math.sin(x)) - 1e-12 for x in (i*0.001 for i in range(60000)))

def overlap(levels, probs, t):               # hbar = 1
    return sum(p*cmath.exp(-1j*e*t) for e, p in zip(levels, probs))

# two levels saturate
Om = 3.0
assert abs(overlap([0, Om], [.5, .5], math.pi/Om)) < 1e-12
assert abs(math.pi/(2*Om/2) - math.pi/Om) < 1e-12

# equally spaced ladder: K mutually orthogonal states, exact cycle bound K/(K-1) * E*tau/pi
for K in (2, 3, 8, 50):
    lv, pr = list(range(K)), [1/K]*K
    step, mean = 2*math.pi/K, (K - 1)/2
    for m in range(1, K):
        assert abs(overlap(lv, pr, m*step)) < 1e-9
    assert abs(K - K/(K - 1)*mean*2*math.pi/math.pi) < 1e-9
    assert K <= 2*mean*2*math.pi/math.pi + 1e-9      # consecutive-tick bound respected

# random states: never orthogonal before pi/(2 E)
rng = random.Random(425)
for _ in range(100):
    lv = [0.0] + [rng.uniform(0, 10) for _ in range(5)]
    pr = [rng.random() for _ in lv]
    pr = [p/sum(pr) for p in pr]
    mean = sum(e*p for e, p in zip(lv, pr))
    assert all(abs(overlap(lv, pr, math.pi/(2*mean)*i/100)) > 1e-9 for i in range(100))

# counterexample 2 (control): fixed energy, many swings, never distinguishable
Eavg = 1.0
for Om in (1e2, 1e4, 1e6):
    p = Eavg/Om
    low = min(abs(overlap([0, Om], [1 - p, p], math.pi/Om*i/50))**2 for i in range(101))
    assert abs(low - (1 - 4*p*(1 - p))) < 1e-9 and low > 0.95
    assert Om/(2*math.pi) > 2*Eavg/math.pi           # periods in unit time beat the tick bound

# counterexample 1: vacuum + two packets of frequency om, narrow Gaussian spectrum of width d
om, d = 1.0, 1e-4
def fidelity(t):                             # |<psi0|psi_t>|^2, packet phase 2 om t, total-energy spread d
    return abs(0.5 + 0.5*cmath.exp(-2j*om*t - (d*t)**2/2))**2
tick = math.pi/(2*om)
ticks = 101
assert all(fidelity(tick*n) < 1e-4 for n in range(1, ticks + 1, 2))     # odd ticks: orthogonal to the start
assert all(abs(fidelity(tick*n) - 1) < 1e-3 for n in range(0, ticks, 2))
t, En = s.symbols("t E", positive=True)
Idot = 2*En*t                                # free light: d2/dt2 of the second moment is 2E
L = En - s.diff(Idot, t)/2
assert L == 0 and s.integrate(L, (t, 0, t)) == 0          # trace zero, end term grows like E t
# control: confined motion, I = I0 + b cos(k t): trace integrates to E*tau over a full period
b, k = s.symbols("b k", positive=True)
Lc = En - s.diff(b*s.cos(k*t), t, 2)/2
assert s.simplify(s.integrate(Lc, (t, 0, 2*s.pi/k)) - En*2*s.pi/k) == 0
print("PASS R425")

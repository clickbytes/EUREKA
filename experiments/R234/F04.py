"""R234/F04: exact checks for interactions (plane, one component)."""
import sympy as sp

t, x, y = sp.symbols("t x y", real=True)
vx, vy, mu, beta = sp.symbols("vx vy mu beta", real=True)
I = sp.I
ax, ay, a0 = [sp.Function(n)(t, x, y) for n in ("ax", "ay", "a0")]
psi = sp.Function("psi")(t, x, y)

def ops(ax, ay, a0, extra):
    B = sp.diff(ay, x) - sp.diff(ax, y)
    Ex = -sp.diff(a0, x) - sp.diff(ax, t)
    Ey = -sp.diff(a0, y) - sp.diff(ay, t)
    Vx = lambda f: (-I * sp.diff(f, x) - ax * f) / mu
    Vy = lambda f: (-I * sp.diff(f, y) - ay * f) / mu
    Fx = lambda f: Ex * f + (Vy(B * f) + B * Vy(f)) / 2
    Fy = lambda f: Ey * f - (Vx(B * f) + B * Vx(f)) / 2
    def G(f):
        out = mu * (Vx(Vx(f)) + Vy(Vy(f))) / 2 + a0 * f
        if extra:
            out += beta * (Fx(Fx(f)) + Fy(Fy(f)))
        return out
    return G, B

# transformed fields written with shifted coordinates
fx = sp.Function("ax")(t, x - vx * t, y - vy * t)
fy = sp.Function("ay")(t, x - vx * t, y - vy * t)
f0 = sp.Function("a0")(t, x - vx * t, y - vy * t)
fp = sp.Function("psi")(t, x - vx * t, y - vy * t)
phase = sp.exp(I * mu * (vx * x + vy * y - (vx**2 + vy**2) * t / 2))

def covariance_defect(extra, a0_rule):
    Gnew, _ = ops(fx, fy, a0_rule, extra)
    new = phase * fp
    lhs = I * sp.diff(new, t) - Gnew(new)
    # translated old operator: chain rule reproduces old derivatives at the shifted point
    Gtr, _ = ops(fx, fy, f0, extra)
    # derivative of translated data at fixed point = total t derivative + v.grad
    dt = lambda h: sp.diff(h, t) + vx * sp.diff(h, x) + vy * sp.diff(h, y)
    B = sp.diff(fy, x) - sp.diff(fx, y)
    Vx = lambda f: (-I * sp.diff(f, x) - fx * f) / mu
    Vy = lambda f: (-I * sp.diff(f, y) - fy * f) / mu
    Ex = -sp.diff(f0, x) - dt(fx)
    Ey = -sp.diff(f0, y) - dt(fy)
    Fx = lambda f: Ex * f + (Vy(B * f) + B * Vy(f)) / 2
    Fy = lambda f: Ey * f - (Vx(B * f) + B * Vx(f)) / 2
    old = mu * (Vx(Vx(fp)) + Vy(Vy(fp))) / 2 + f0 * fp
    if extra:
        old += beta * (Fx(Fx(fp)) + Fy(Fy(fp)))
    rhs = phase * (I * dt(fp) - old)
    d = (lhs - rhs) / phase
    return sp.simplify(sp.expand(d.doit()))

good = f0 + vx * fx + vy * fy
assert covariance_defect(False, good) == 0
assert covariance_defect(True, good) == 0      # velocity-dependent term is covariant
assert covariance_defect(False, f0) != 0       # negative control: wrong field rule

# the counterexample breaks the velocity relation: [x,[x,G]] differs
def dcomm(G, f):
    return G(x * x * f) * 1 - 2 * x * G(x * f) + x * x * G(f)   # [[G,x],x] f

free, B = ops(ax, ay, a0, False)
full, _ = ops(ax, ay, a0, True)
assert sp.simplify(sp.expand(dcomm(free, psi) + psi / mu)) == 0
extra = sp.expand(dcomm(full, psi) - dcomm(free, psi))
ratio = sp.simplify(extra / (beta * B**2 * psi / mu**2))
assert ratio == -2
# position-dependent mass: the needed shift (mu - 1/M) v changes B
shiftf = mu - 1 / (1 + x**2)
assert sp.simplify(sp.diff(shiftf * vy, x) - sp.diff(shiftf * vx, y)) != 0
# gauge covariance of the velocity-dependent operator
chi = sp.Function("chi")(t, x, y)
gauged, _ = ops(ax + sp.diff(chi, x), ay + sp.diff(chi, y), a0 - sp.diff(chi, t), True)
defect = sp.exp(-I * chi) * gauged(sp.exp(I * chi) * psi) - (full(psi) - sp.diff(chi, t) * psi)
assert sp.simplify(sp.expand(defect.doit())) == 0
# the minimal form implies the velocity relation (so the relation restates it)
vel = lambda f: I * (free(x * f) - x * free(f))
assert sp.simplify(x * vel(psi) - vel(x * psi) - I * psi / mu) == 0
print("PASS F04")

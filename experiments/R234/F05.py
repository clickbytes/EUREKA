"""R234/F05: exact checks for the logarithmic nonlinearity."""
import sympy as sp

t, x, v = sp.symbols("t x v", real=True)
mu, beta, ell = sp.symbols("mu beta ell", positive=True)
I = sp.I
# stationary Gaussian
s2 = 1 / (2 * mu * beta)
w = sp.symbols("w")
psi = sp.exp(-x**2 / (2 * s2) - I * w * t)
res = I * sp.diff(psi, t) + sp.diff(psi, x, 2) / (2 * mu) + beta * (-x**2 / s2) * psi
res = sp.expand(sp.simplify(res / psi))
assert sp.diff(res, x) == 0 and len(sp.solve(res, w)) == 1
bad = sp.exp(-x**2 / (4 * s2))
assert sp.diff(sp.simplify((sp.diff(bad, x, 2) / (2 * mu) - beta * x**2 / (2 * s2) * bad) / bad), x) != 0
# Galilean covariance: boost a general solution and compare
f = sp.Function("f")(t, x)
dt = lambda h_: sp.diff(h_, t) + v * sp.diff(h_, x)
fs = sp.Function("f")(t, x - v * t)
rho = sp.Function("rho", real=True)(t, x - v * t)   # |psi|^2, unchanged by the phase
phase = sp.exp(I * mu * (v * x - v**2 * t / 2))
new = phase * fs
lhs = I * sp.diff(new, t) + sp.diff(new, x, 2) / (2 * mu) + beta * sp.log(rho) * new
rhs = phase * (I * dt(fs) + sp.diff(fs, x, 2) / (2 * mu) + beta * sp.log(rho) * fs)
assert sp.simplify(((lhs - rhs) / phase).doit()) == 0
# separability, and failure of additivity
p, q = sp.symbols("p q", positive=True)
assert sp.expand_log(sp.log(p * q), force=True) == sp.log(p) + sp.log(q)
# not additive: the log flow of a sum is not the sum of the flows
flow = lambda z: z * sp.exp(I * sp.log(z**2))
assert abs((flow(sp.Integer(2)) - 2 * flow(sp.Integer(1))).evalf()) > 0.1
# Lipschitz identity and bound at sample points
z1, z2 = 3 + 4 * I, 1 - 2 * I
L = sp.im(sp.expand((z2 * sp.log(5) - z1 * sp.log(25)) * sp.conjugate(z2 - z1)))
assert sp.simplify(sp.expand_log(L - sp.im(sp.expand(z1 * sp.conjugate(z2 - z1))) * sp.log(sp.Rational(1, 5)), force=True)) == 0
assert abs(L.evalf()) <= 2 * abs(z2 - z1) ** 2

# signalling witness on two sites
sy = sp.Matrix([[0, -I], [I, 0]])
def mean_sy(vecs):
    tot = 0
    for vec in vecs:
        e = evolve(vec)
        tot += (e.H * sy * e)[0] / 2
    return sp.simplify(sp.expand_complex(tot))

r = sp.Rational
rot = [sp.Matrix([r(3, 5), r(4, 5)]), sp.Matrix([r(-4, 5), r(3, 5)])]

def joint_sy(rows):
    """B's <sigma_y> for Psi(a,b)=rows[a][b]/sqrt2 under the joint log flow."""
    tot = 0
    for u in rows:
        e = evolve(u / sp.sqrt(2))
        tot += (e.H * sy * e)[0]
    return sp.simplify(sp.expand_complex(tot))

def evolve_amp(z):
    return 0 if z == 0 else z * sp.exp(I * beta * t * sp.log(z**2))

evolve = lambda vec: sp.Matrix([evolve_amp(z) for z in vec])
assert joint_sy([sp.Matrix([1, 0]), sp.Matrix([0, 1])]) == 0     # A does nothing
val = joint_sy(rot)                                              # A rotates, no collapse
assert sp.simplify(val - r(24, 25) * sp.sin(beta * t * sp.log(r(16, 9)))) == 0
assert val.subs({beta: 1, t: 1}).evalf() != 0
# transition probability changes
amp = (evolve(rot[0]).H * evolve(sp.Matrix([1, 1]) / sp.sqrt(2)))[0]
prob = sp.expand_complex(amp * sp.conjugate(amp))
alpha = beta * t * sp.log(r(16, 9))
assert abs((prob - (25 + 24 * sp.cos(alpha)) / 50).subs({beta: 1, t: r(7, 3)}).evalf(30)) < 1e-25
# interferometer phase
tau = sp.symbols("tau", positive=True)
T = sp.symbols("T", positive=True)
dphi = beta * T * (sp.log(p) - sp.log(tau * p))
assert sp.simplify(sp.expand_log(dphi, force=True) - beta * T * sp.log(1 / tau)) == 0
print("PASS F05")

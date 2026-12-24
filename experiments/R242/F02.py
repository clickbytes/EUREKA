"""R242/F02: exact checks of the statistical route. ln of a rational is a sum over primes."""
from itertools import product
from sympy import Rational as R, Symbol, factorint, expand, exp, log, simplify

def ln(q):
    q = R(q)
    return (sum(e * Symbol(f"L{p}") for p, e in factorint(q.p).items())
            - sum(e * Symbol(f"L{p}") for p, e in factorint(q.q).items()))

def H(ps):
    return expand(-sum(p * ln(p) for p in ps if p))

def D(p, q):
    return expand(sum(a * (ln(a) - ln(b)) for a, b in zip(p, q) if a))

def bern(p):
    return [1 - p, p]

# identity on a permutation: bits (S,h,c), S starts in an arbitrary state
s, h, c = R(2, 7), R(1, 3), R(1, 5)
states = list(product((0, 1), repeat=3))
P0 = {x: bern(s)[x[0]] * bern(h)[x[1]] * bern(c)[x[2]] for x in states}
image = states[3:] + states[:3]
image[1], image[5] = image[5], image[1]
P1 = {y: P0[x] for x, y in zip(states, image)}
marg = [[sum(v for x, v in P1.items() if x[i] == b) for b in (0, 1)] for i in range(3)]
prod = [marg[0][x[0]] * bern(h)[x[1]] * bern(c)[x[2]] for x in states]
Dtot = D([P1[x] for x in states], prod)
# beta_i eps_i = ln((1-p)/p) ; Q_i = eps_i (p_i0 - p_i1)
bQ = ln((1 - h) / h) * (h - marg[1][1]) + ln((1 - c) / c) * (c - marg[2][1])
assert expand(bQ - (H(marg[0]) - H(bern(s)) - Dtot)) == 0
assert expand(bQ - (H(marg[0]) - H(bern(s)) + Dtot)) != 0   # negative control: sign

# reversible limit: N swaps with fresh bath qubits, x=beta*eps
def dsum(ps, xs):
    return expand(sum(D(bern(a), bern(b)) + D(bern(b), bern(a)) for a, b in zip(ps, ps[1:])))

for ws in ([4, 2], [4, 3, 2], [8, 7, 6, 5, 4, 3, 2]):     # x = ln w
    ps = [R(1, 1 + w) for w in ws]
    xs = [ln(w) for w in ws]
    lhs = dsum(ps, xs)                                    # both isotherms
    rhs = expand(sum((b - a) * (xa - xb) for a, b, xa, xb in zip(ps, ps[1:], xs, xs[1:])))
    assert expand(lhs - rhs) == 0
# Otto case N=1: eta = eta_C - D/(beta_c Q_h)
L2 = Symbol("L2")
beta_h, beta_c = 1, 4
w1, w2 = L2, L2 / 2                    # beta_h w1 = ln2, beta_c w2 = ln4
ph, pc = R(1, 3), R(1, 5)
Qh, Qc = w1 * (ph - pc), -w2 * (ph - pc)
Dbath = expand(D(bern(pc), bern(ph)) + D(bern(ph), bern(pc)))
assert expand(beta_h * Qh + beta_c * Qc + Dbath) == 0
eta, etaC = (Qh + Qc) / Qh, 1 - R(beta_h, beta_c)
assert eta.simplify() == R(1, 2) and etaC == R(3, 4)
assert (etaC - Dbath / (beta_c * Qh)).simplify() == eta.simplify()
# countermodels: each evaluates the bound that it breaks
b = R(1, 3)
erased = [R(1), R(0)]                                     # MES: both states to ground
Qh, Qc = 0, b - erased[1]                                 # hot bath untouched
W = Qh + Qc
assert sum(erased) == 1 and W > (1 - R(1, 2)) * Qh        # bound with beta_h/beta_c=1/2
pops = [R(1, 2), R(1, 10), R(2, 5)]                       # CAN: levels 0,1,2
after = [pops[0], pops[2], pops[1]]
assert sum(i * p for i, p in enumerate(pops)) - sum(i * p for i, p in enumerate(after)) == R(3, 10)
pinv = R(3, 4)                                            # beta_h=-2 with eps=ln(3)/2
Qh = pinv - (1 - pinv)
bh, bc = -2, -1
eps = log(3) / 2
assert simplify(exp(-bh * eps) - pinv / (1 - pinv)) == 0
W = Qh
assert Qh > 0 and bh * Qh + bc * 0 <= 0 and W > (1 - R(bh, bc)) * Qh
# RET: one-bath work, engine entropy pays
joint = {(0, 0): 1 - b, (0, 1): b, (1, 0): 0, (1, 1): 0}
joint[(0, 1)], joint[(1, 0)] = joint[(1, 0)], joint[(0, 1)]
Q = b - sum(v for (s_, e), v in joint.items() if e == 1)
SS = H([1 - b, b])
assert Q == b
assert expand(ln((1 - b) / b) * Q - (SS - D([1, 0], bern(b)))) == 0
# ADE: after the N=1 cycle (eta=1/2) leave J n_h n_c switched on, J<0
q = R(1, 3) - R(1, 5)                                     # Q_h per unit hot gap
ph_end, pc_end = R(1, 5), R(1, 3)                         # baths end with swapped populations
for J in (-1, -100):
    W = q / 2 - J * ph_end * pc_end
    assert W / q == R(1, 2) - J * R(1, 15) / q and W / q > R(3, 4)
print("PASS F02")

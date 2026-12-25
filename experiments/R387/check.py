"""R387. Exact symbolic and integer controls for finite overlapping shifts."""
from math import gcd
from sympy import Rational as R, Symbol, cos, diff, pi, simplify, sin, sqrt, symbols

a, b, x, A, B, tau, epsilon = symbols("a b x A B tau epsilon", positive=True)
L = a+b
slope = (A+B)/L
assert simplify((A-slope*a)-(-B+slope*b)) == 0
assert simplify((A-slope*a)-a*b/L*(A/a-B/b)) == 0
assert simplify(b+a-L) == 0
assert (x-b).subs(x, b) == 0

alpha = (sqrt(5)-1)/2
assert simplify(alpha**2+alpha-1) == 0
for p, q in [(987, 1597), (610, 987)]:
    assert gcd(p, q) == 1
    assert abs(p*p+p*q-q*q) == 1
    assert alpha > R(1, 2) and R(p, q) > R(1, 2)
    assert simplify((alpha-R(p, q))*(alpha+R(p, q)+1) + R(p*p+p*q-q*q, q*q)) == 0

tol = R(1, 10**6)
count = 1597
gap_bound = R(1, count) + R(count-1, count**2)
assert gap_bound < R(2, count)
assert (count-1)*tol+R(2, count) < R(285, 100000)

n = 987
assert R(1, 4*n**2) < tol
assert R(1, 4*n)*R(7, 22) > R(80, 10**6)  # π<22/7
wave = sin(2*pi*n*x)/(4*pi*n)
assert wave.subs(x, R(1, 4*n)) == 1/(4*pi*n)
assert diff(wave, x) == cos(2*pi*n*x)/2
assert simplify(wave.subs(x, x+1)-wave) == 0

k = Symbol("k", integer=True)
periodic = x + tau*sin(2*pi*x/tau)/(4*pi)
assert simplify(periodic.subs(x, x+k*tau)-periodic-k*tau) == 0
assert periodic.subs(x, tau/4)-tau/4 == tau/(4*pi)

# A short-window exact local witness with missing arc (4/5,1) seconds.
# Start at 9/10. Intermediate positions are 9/10+j*alpha minus whole turns.
turns = [0, 1, 2, 2, 3, 3]
orbit = [R(9, 10)+j*alpha-k for j, k in enumerate(turns)]
assert all(R(4, 5) < value < 1 for value in (orbit[0], orbit[-1]))
assert all(0 < value < R(4, 5) for value in orbit[1:-1])
assert all(simplify(y-x) in [alpha, alpha-1] for x, y in zip(orbit, orbit[1:]))
print("PASS R387 F01-F05: wrapped residual, exact gap and tolerance, gain ripple, finite return")

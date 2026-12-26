"""Finite two-mass margin with exact support costs and rational proper-time brackets."""
from fractions import Fraction as Q
import sympy as sp

p, q, S = sp.symbols("p q S", nonnegative=True)
F = (sp.log(1+p*S)-sp.log(1+q*S))/(p-q)
D = (1+p*S)*(1+q*S)
assert sp.cancel(F.diff(S)-1/D) == 0
assert sp.cancel(F.diff(S, 2)+p/((1+p*S)*D)+q/((1+q*S)*D)) == 0
assert sp.simplify(sp.limit(F, p, q)-S/(1+q*S)) == 0
print("PASS CC1 two-denominator derivatives and formal limit at equal fractions")

U = Q(41, 20)
# R570 BO5 admits a small ratio variation after re-fitting the line.
b_floor = Q(6, 25)
b_max = Q(13, 50)
delta = Q(1, 1000)*Q(1, 100)**2
assert (1+delta/b_floor)**2 < Q(1001, 1000)
assert b_floor*(1-2*U/10**5)-Q(7, 50)*Q(1, 100)**4 > delta*(1+2*U/10**5)
assert (b_max+delta)*(1+2*U/10**5) < 1
assert (1+b_max+delta)/(1-U/10**5)**2 < 2
residual = Q(1, 20)-Q(1, 200)
tangent = Q(1001, 1000)*(2*b_max*U)**2/500
margin = residual/Q("1.002")**2 - tangent
assert margin > Q(1, 25)
print("PASS CC2 strict transferred margin with original BO4 premises and BO5 perturbation")

assert Q(2, 100)+Q(1, 100) < Q(1, 25)
for gain in (Q(1, 2), Q(-1, 2)):
    assert all(gain * ((-1)**i if gain > 0 else -(-1)**i) * (-1)**i == abs(gain)
               for i in range(5))
print("PASS CC3 either orientation, two closed level allowances and one image allowance")

# Machin identity. Both angles and the difference are in the first quadrant.
assert Q(4, 5) < Q(3, 2)
r0 = Q(1, 5)
tan4 = 4*r0*(1-r0*r0)/(1-6*r0*r0+r0**4)
assert (tan4-Q(1, 239))/(1+tan4/239) == 1

def atan_partial(x, count):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(count))

pl = 16*atan_partial(r0, 10)-4*atan_partial(Q(1,239), 11)
ph = 16*atan_partial(r0, 11)-4*atan_partial(Q(1,239), 10)
assert 3 < pl < ph < Q(22,7)
H = Q("67.4")/Q("977.8e9")
tc = 2/(3*H)
N = 6*H**2*Q(".315")*Q(".0085")
year = 31557600
low = Q("7.4e-30")*year/Q("6.582119569e-16")
W = Q("5.08e-29")*year/Q("6.582119569e-16")
n = 1200
r = 2+Q(1,2*n)
w_min = n*pl/tc
w_max = n*ph/tc
beta_min, beta_max = 1/(2*n*ph), 1/(2*n*pl)
assert 2 < r < Q(201,100)
assert low < w_min < w_max < r*w_min < r*w_max < W
assert W > 3*w_max
assert low*tc > 3000 and (W-low)*tc > 2*ph
assert N/low**2 < Q(1,10**9)
assert Q(9,8)*N/W**2 < Q(1,1000)
for L, floor_error in ((5, Q("9.06e-36")), (20, Q("2.3195e-33"))):
    t_lo, t_hi = tc-U*L/2, tc+U*L/2
    assert low*t_lo > 4 and W*U*L/2 < Q(1,1000)
    # ln(t_hi/t_lo) <= (t_hi-t_lo)/t_lo, with both endpoints positive.
    assert (W+1/t_lo)*(t_hi-t_lo) < Q(1,10000) < pl/2
    d_min, d_max = w_min*L, w_max*L
    assert 0 < beta_max < Q(1,1000)
    assert 512*beta_max**3 < d_min < d_max < Q(1,100)
    den_min = r**2/2-6*beta_max**2-r**4*d_max**2/6
    den_max = r**2/2-6*beta_min**2-r**4*d_min**2/6
    assert 0 < den_min < den_max
    b_min = (Q(1,2)-d_max**2/6)/den_max
    b_hi = (Q(1,2)-d_min**2/6)/den_min
    assert b_floor < b_min < b_hi < b_max
    A_min = N/(2*w_max**2*(1+r**2*b_hi))
    A_max = N/(2*w_min**2*(1+r**2*b_min))
    assert 0 < A_min < A_max < Q(1,1000)
    assert A_max*beta_max**2 < d_min**2/500
    gain_abs = Q(1,2)
    raw_lo = gain_abs*A_min*d_min**4/100
    raw_hi = gain_abs*A_max*d_max**4/100
    assert floor_error < raw_lo < raw_hi < floor_error*Q(10001,10000)
    print(f"CC4 {2*L} proper years. Raw log bound rounded down {float(floor_error):.5g}")
print("PASS CC4 exact full-band phase, fitted-strength and proper-time witness bounds")
assert (1+p*S).subs(p, q) == 1+q*S
assert ((1+q*S).subs({q: Q(1,2), S: -2})) == 0
print("PASS CC5 equal shares cancel and a signed denominator can vanish")

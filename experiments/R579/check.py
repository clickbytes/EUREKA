"""P188. Joint exact controls in calibrated proper-time units."""
from fractions import Fraction as Q
import sympy as sp

S = sp.symbols("S", nonnegative=True)
assert sp.log(1+S).diff(S,2).subs(S,0) == -1
assert sp.log(1+S).diff(S).subs(S,0) == 1
print("PASS BX1 first-order agreement and second-order distinction")
assert Q(21,20) < Q(47,50)*Q(9,8)
assert Q(9,8)*Q(8,9) == 1
assert 2*Q(41,20)*Q(1,1000)+Q(1,10000) < Q(1,100)
print("PASS BX2 slack and a joint short window at W L <= 1/1000")
assert Q(9998,10000)-Q(99978,100000) == Q(1,50000)
assert Q(3,1000)-Q(1,1000) == Q(1,500)
assert 2*Q(1,100000) == Q(1,50000)
print("PASS BX3 limiting contrast gap and closed two-sided tie")
a,s,h,r = sp.symbols("a s h r", real=True)
assert sp.simplify((1-r)*a+r*(a+s*h)-(a+s*r*h)) == 0
assert 2*Q(1,100) < Q(1,25)
assert 4-Q(3,16)-Q(4,3) > 0
print("PASS BX4 barycentric cancellation, inflection sign and two budgets")
x = sp.symbols("x", real=True)
assert sp.series(sp.log(sp.sinh(x)/x),x,0,4).removeO() == x**2/6
print("PASS BX5 uniform gate second cumulant")

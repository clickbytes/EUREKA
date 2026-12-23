"""E-126. Exact controls for two different calibrated experiments."""
import sympy as sp

R = sp.Rational
b, U, J, Q, j, Y = sp.symbols("beta U J Q j Y", real=True)
r = sp.sqrt(1-b**2)
K = (1-r)**2/2
L = -U*r-J*K
p_c = sp.diff(L, b)
H = b*p_c-L


def equal(left, right):
    assert sp.simplify(left-right) == 0


equal(p_c, b*((U-J)/r+J))
equal(sp.diff(p_c, b), (U-J)/r**3+J)
equal(L-L.subs({U: U+Q, J: J+j}), r*Q+K*j)
equal(H.diff(J), 1-1/r+b**2/2)
equal(H.diff(J)-H.diff(b)*p_c.diff(J)/p_c.diff(b), K)
inverse = (Y-r*Q)/K
equal(inverse.diff(b).subs(Y, r*Q+K*j), b*(Q-j*(1-r))/(r*K))
equal(sp.limit(b**4/K, b, 0), 8)
equal(sp.limit(K/p_c**4, b, 0), 1/(8*U**4))
for sign in (-1, 1):
    speed = sign*R(3, 5)
    inv = inverse.subs({b: speed, Q: 1})
    equal(inv.subs(Y, R(4, 5)), 0)
    equal(inv.subs(Y, R(41, 50)), 1)
    equal(inv.subs(Y, R(81, 100)), R(1, 2))
    assert inv.subs(Y, R(513, 700)) < 0
    equal(inv.diff(Y), 50)
assert K.subs(b, 0) == 0
first = {U: R(81, 70), J: 0, b: R(4, 5)}
second = {U: R(151, 70), J: R(1, 2), b: R(3, 5)}
for row in (first, second):
    equal(p_c.subs(row), R(54, 35))
equal(H.subs(second)-H.subs(first), R(513, 700))
equal(1/(K.subs(second)-K.subs(first)), -R(50, 3))
# j = Q and q > U2. Check both endpoints with separate momenta.
left = {U: 5, J: 0, b: R(12, 13)}
right = {U: R(35, 3), J: R(20, 3), b: R(4, 5)}
for row in (left, right):
    equal(p_c.subs(row), 12)
equal(H.subs(right)-H.subs(left), R(62, 15))
equal((12+R(35, 6))-(12+R(5, 2)), R(10, 3))
# At q = U the two expressions for the limiting energy agree.
equal(U+U**2/(2*U), U+U/2)
print("R202/F03 matched-speed calibration, inverse signs and contact controls PASS")

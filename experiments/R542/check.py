"""Common finite-gate aliases with irrational ratios and clock ticks."""
import sympy as s

pi = s.pi
T1, T2, T3 = s.sqrt(2), s.S.One, s.sqrt(3)
w = pi*(1-1/T1)/2
v = pi*(1+1/T1)/2
assert s.simplify((v-w)*T1/pi)==1
assert s.simplify((v+w)*T2/pi)==1
assert all(s.simplify((v+sign*w)*T3/pi).is_rational is False for sign in (-1,1))
assert all(s.degree(s.minpoly(2*w*T/pi)) > 1 for T in (T1,T2,T3))
print("PASS AM1-AM2 two opposite signs and a separating third cadence")
A = s.symbols("A", real=True)
assert [s.cos(pi/2+j*pi) for j in range(5)] == [0]*5
assert [s.cos(j*pi) for j in range(5)] == [1,-1,1,-1,1]
print("PASS AM3 two phase branches of the alternating cadence")
# Width 1/2, effective signed coefficient equal to one, mean set to A.
for omega in (w,v):
    assert 0 < omega/2 < pi
    U = omega/s.sin(omega/2)
    assert s.simplify(U*s.sin(omega/2)/omega) == 1
    assert (A-U/2)+U/2 == A
print("PASS AM4 nonzero gate and common calibration per candidate")
tick = s.symbols("tick", positive=True)
k,n = s.symbols("k n", integer=True, positive=True)
om = s.symbols("omega", positive=True)
assert s.expand(2*(om+k*pi/tick)*n*tick - 2*om*n*tick) == 2*pi*k*n
assert s.simplify(s.sin(om*tick+k*pi)**2-s.sin(om*tick)**2)==0
print("PASS AM5 common tick and width equal to one tick")

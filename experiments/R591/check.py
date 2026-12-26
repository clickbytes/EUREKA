"""R591. Reported input substitutions and signed operator challenges."""
from pathlib import Path
import re
from math import sqrt
from sympy import symbols, expand, Matrix, Rational as R, simplify
freq=2466061102474880
assert freq-2466061102474851==29
assert abs(1e15*29/freq*12/44-3.2)<.05
assert abs(1e15*57/freq*12/44-6.3)<.05
print("PASS D5-04 optical sign reversal, calendar slope and quoted uncertainty")
assert abs(sqrt(2.3**2+1.5**2)-2.746)<.0005
assert R(1,4)*(1-R(1,4))-R(3,4)*(1-R(3,4))==0
print("PASS D2-05 acceleration error convention and zero derivative at nonzero contrast")
tau=2196980.3e-12
assert abs(1/tau-455170.2170)<.0001
assert abs(2.2e-12/tau**2-.4558)<.0001
assert abs(sqrt(2.1**2+.7**2)-2.2)<.02
print("PASS D6-04 decay conversion with the same rest calibration")
assert abs(64.419e-6/tau-29.32161021)<1e-8
assert abs(64.419e-6/(29.33*tau)-1+.000286048)<1e-9
print("PASS D1-03 conditional ring boost and signed offset")
r,s,d,k,h,b,t,offset=symbols('r s d k h b t offset',real=True)
w=Matrix([1-r,-1,r])
assert simplify(w.dot(Matrix([offset,offset+s*r,offset+s])))==0
assert expand(d*k*h*b-k*d*h*b)==0
trial=Matrix([1,0,0])
miss=Matrix([0,0,1])
assert w.dot(trial-miss).subs(r,R(1,3))==R(1,3)
assert Matrix([[d,-k]])*Matrix([k,d])==Matrix([[0]])
assert Matrix([[d,-k]]).subs({d:0,k:0}).rank()==0
print("PASS P188 linear reference, exact rival, unequal supports and both reader zeros")
for name in ['D1-03','D2-05','D5-04','D6-04','P188']:
    s=Path(__file__).with_name(name+'.md').read_text()
    assert set(map(int,re.findall(r'L([0-9]+)[ .·]',s)))==set(range(11)),name
print("PASS D scope five sets of eleven labels")

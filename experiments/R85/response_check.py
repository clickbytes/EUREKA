"""Symbolic spatial trace and rank checks for R85 T05."""
import sympy as s
from pathlib import Path
import runpy
x,t=s.symbols('x t',real=True)
avg=lambda f,var:s.integrate(s.expand_trig(f),(var,0,2*s.pi))/(2*s.pi)
field=2*s.cos(t-x)+2*s.cos(t+x)
trace=s.simplify(-9*avg(field**2,t))
assert s.trigsimp(trace+72*s.cos(x)**2)==0
assert s.simplify(avg(trace,x)+36)==0
weight=1+s.cos(2*x)
assert avg(weight,x)==1
assert s.simplify(avg(weight*trace,x)+54)==0
assert (avg(trace,x)+100)/100==s.Rational(16,25)
assert (avg(weight*trace,x)+100)/100==s.Rational(23,50)
phase=s.symbols('phase',real=True)
incoherent=-9*avg((2*s.cos(t-x)+2*s.cos(t+x+phase))**2,t)
assert s.simplify(avg(avg(incoherent,phase)*weight,x)+36)==0
print('PASS coherent spatial contrast 23/50, uniform and incoherent 16/25, closed matched-energy 0')
runpy.run_path(str(Path(__file__).with_name('response_design.py')),run_name='__main__')

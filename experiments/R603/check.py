"""Charge chart and held finite corrections. No source fit."""
from fractions import Fraction as Q
import sympy as sp

x, y, a, b, d, h, j, L = sp.symbols("x y a b d h j L", positive=True)
levels=[x-h,x,x+j]


def hydrogen(t):
    return 1+t-L*t/(1+t)


def chord(f):
    return (j*f(x-h)+h*f(x+j))/(h+j)-f(x)


gap=L*h*j/((1+x-h)*(1+x)*(1+x+j))
matrix=sp.Matrix([[1,t,hydrogen(t)] for t in levels])
assert sp.cancel(chord(hydrogen)-gap) == 0
assert sp.cancel(matrix.det()-(h+j)*gap) == 0
assert sp.simplify(sp.diff(hydrogen(x),x,2)-2*L/(1+x)**3) == 0
assert sp.cancel(chord(lambda t:a+b*t)) == 0
assert sp.cancel(chord(lambda t:t*t)) == h*j
print("PASS D6-01 level determinant and interpolation remainder")
p, q, m = sp.symbols("p q m",positive=True)
middle=sp.sqrt(p*q)
delta=L*(m-p)*(q-m)/(m*p*q)
assert sp.simplify(sp.diff(delta,m).subs(m,middle))==0
assert sp.simplify(delta.subs(m,middle)-L*(1/sp.sqrt(p)-1/sp.sqrt(q))**2)==0
for excursion in [Q('0.02'),Q('0.01'),Q('1.72e-21')]:
    x0=Q(1,1836)
    jump=x0*excursion
    residual=Q(1,2*137**2)*jump**2/((1+x0)*((1+x0)**2-jump**2))
    print("relative half span",float(excursion),"gap",float(residual),"nearest line",float(residual/2))
assert residual/2<Q('1.2e-53')
X,Z,U=sp.symbols('X Z U',real=True)
gain=sp.symbols("gain",real=True)
chart=sp.Matrix([sp.exp(Z),hydrogen(sp.exp(Z))+gain*U])
assert sp.simplify(chart.jacobian([Z,U]).det()-gain*sp.exp(Z))==0
assert sp.simplify(sp.exp(Z)*sp.diff(hydrogen(sp.exp(Z)),Z,2)-
                   sp.exp(Z)*sp.diff(hydrogen(sp.exp(Z)),Z)-
                   2*L*sp.exp(3*Z)/(1+sp.exp(Z))**3)==0
print("PASS P188 curved levels on one coordinate and independent tangent test")
t, gamma, u0, C = sp.symbols("t gamma u0 C", positive=True)
branch=1+x-gamma**2*(1+1/x)/2
assert sp.cancel(sp.diff(branch,x,2)+gamma**2/x**3)==0
threshold=(1-t/u0)**2*sp.exp((a+2/u0)*t+d*t**2)
assert sp.simplify(sp.diff(threshold,t,2).subs(t,0)-a*a-2*d+2/u0**2)==0
print("PASS D6-03 held pole and adverse second derivative")
def mass(mass_label, coupling):
    return mass_label+x-coupling*mass_label*x/(mass_label+x)


def wedge(first,second):
    return first.diff(x)*second-second.diff(x)*first


base, excited, isotope=mass(1,L),mass(1,L/4),mass(d,L)
assert sp.cancel(wedge(base,excited)+3*L*(1-x)/(4*(1+x)))==0
assert sp.cancel(sp.diff(wedge(base,isotope),x)-base.diff(x,2)*isotope+
                 isotope.diff(x,2)*base)==0
print("PASS D2-05 signed neutral force minors")
reported = Q('109679.04356475')+Q('.0007943407')-Q('.27261653')
assert reported==Q('109678.7717425607')
cal=Q(1)/Q('1836.152673426')
ion=100*reported*Q('2.42631023538e-12')*cal
assert Q('1.44930609e-8')<ion<Q('1.44930610e-8')
cost = -L**2*x**2/(2*(1+x)**3)
assert sp.cancel(cost.diff(x,2)+L**2*(1-4*x+x*x)/(1+x)**5)==0
print("PASS D5-01 signed threshold, inverse centimetre conversion and recoil curvature",float(ion))

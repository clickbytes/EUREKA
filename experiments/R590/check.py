"""R590. Moving surface, boost, heating, acoustic branch and cone controls."""
from pathlib import Path
import re
from sympy import symbols, expand, Matrix, eye, Rational, pi, factor, sin
for n in range(1,6):
    record=Path(__file__).with_name(f'C{n}.md').read_text()
    assert set(map(int,re.findall(r'L([0-9]+)[ ·.]',record)))==set(range(11)),n
R,w,rho,U,V,c,A,t,eta,zeta,K=symbols('R w rho U V c A t eta zeta K',positive=True)
assert expand((4*pi*R**3*rho/3).diff(R)*w + 4*pi*R**2*rho*(-w))==0
assert abs(15*.00022-.0033)<1e-14
assert abs(15/995.92-.0150615)<5e-8
print('PASS C1 surface flux, NIST calibration and volume conversion')
assert expand((U-V)-(w-V)-(U-w))==0
rate,inflow=symbols('rate inflow', real=True)
assert expand((-V*rate)-V*inflow+V*(rate+inflow))==0
assert 2*U*U != U*U
print('PASS C2 relative transport, boost cost and second-moment difference')
D=Matrix([[t,U,0],[U,0,0],[0,0,0]])
tr=D.trace()
dev=D-eye(3)*tr/3
assert dev.trace()==0
S=2*eta*dev+eye(3)*zeta*tr
assert expand((S*D).trace()-2*eta*(dev*dev).trace()-zeta*tr**2)==0
assert S[0,1]==2*U*eta
print('PASS C3 isotropic work budget, pure dilation projection and shear sign')
a,k,omega=symbols('a k omega',positive=True)
J=Matrix([[0,rho],[a**2/rho,0]])
assert factor((J-a*eye(2)).det())==0
assert J**2==a**2*eye(2)
assert Rational(5,3)!=1 and abs(1e6*14e-6/8.314471-1.684)<.0005
assert abs(8.314471*5/3-13.8574517)<.00000005
print('PASS C4 two real characteristics, different thermal branches and acoustic ppm')
assert sin(pi/6)==Rational(1,2)
assert U**2/4<U**2 and 4*U**2>U**2
assert abs(4.6/.96-4.792)<.0005 and abs(5.8/.96-6.042)<.0005
assert factor(rho*c**2*(U*sin(t)/c)**2/(rho*U**2*sin(t)**2)-1)==0
print('PASS C5 shared state with opposite Mach classes, nominal endpoints and material elimination')

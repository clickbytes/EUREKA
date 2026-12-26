"""R593 exact identities and documented observational reductions."""
from pathlib import Path
import re
from sympy import Matrix, Rational as R, cosh, exp, simplify, symbols, expand, sqrt, diag

directory = Path(__file__).resolve().parent


def profile():
    b, x, c, d, z, v = symbols('b x c d z v', real=True)
    levels = [(x+i)*b + c*z**i + d*v**i for i in range(5)]
    a, f, g = [levels[i]-2*levels[i+1]+levels[i+2] for i in range(3)]
    H = (x+1)*levels[0]-x*levels[1]
    J = H*(a-f)**2 - a**2*((1+x)*a-x*f)
    K = a*g - f**2
    p, r = 1-z, 1-v
    assert expand(a - c*p**2 - d*r**2) == 0
    assert expand(f - c*p**2*z - d*r**2*v) == 0
    assert expand(H - c*(1+x*p)-d*(1+x*r)) == 0
    assert expand(K - c*d*p**2*r**2*(z-v)**2) == 0
    assert expand(J - c*d*(p-r)**2*((p+r+x*p*r)*(a-f)+p*r*a)) == 0
    assert expand(J.subs(d, 0)) == 0
    assert expand(J.subs(v, 1) - d*(a-f).subs(v, 1)**2) == 0
    witness = {x:1, z:R(1,2), v:R(2,3), c:12, d:-36}
    assert [expr.subs(witness) for expr in (a, f, H, J)] == [-1, -R(7,6), -30, 0]
    assert (f/a).subs(witness) > 1
    edge = {x:1, z:R(1,2), v:1, c:1, d:1}
    assert [expr.subs(edge) for expr in (a, f, H, J, K)] == [R(1,4), R(1,8), R(5,2), R(1,64), 0]
    print('PASS signed shape, four- and five-radius identities, cubic false pass and inverse limb')


def reader():
    m, q, s, h, n, B, k, A = symbols('m q s h n B k A', real=True)
    def contrast(curve):
        return 2*curve.subs(s,1)-(1-h)*curve.subs(s,1/(1-h))-(1+h)*curve.subs(s,1/(1+h))
    y = m*(s-1)+n*B**2*(s-1)**2/2
    assert simplify(contrast(y)+n*B**2*h**2/(1-h**2)) == 0
    rival = m*s*exp(q-q/s)/(1+q)
    assert simplify(rival.diff(s).subs(s,1)-m) == 0
    assert simplify(rival.diff(s,2)-m*q**2*exp(q-q/s)/((1+q)*s**3)) == 0
    assert simplify((contrast(rival)+2*m*(cosh(q*h)-1)/(1+q)).rewrite(exp)) == 0
    assert -R(277,100)*A+k*B - R(277,601)*(-R(601,100)*A) == k*B
    print('PASS divided curvature, range imitator, central sign and optical weights')


def clocks():
    masks = Matrix([[-R(1,2), 1, -R(1,2), 0], [0, -R(12,13), 1, -R(1,13)]])
    dates = Matrix([[1,t] for t in (0,7,14,98)])
    assert masks*dates == Matrix.zeros(2,2)
    assert dates.row_join(Matrix([1,0,0,0])).rank() == 3
    assert masks*Matrix([9,-5,9,-3])/100 == Matrix([-R(7,50),R(9,65)])
    cov = masks*diag(*[R(x,100)**2 for x in (15,21,13,15)])*masks.T
    assert abs(cov[0,1]+R('.04915769')) < R('0.00000001')
    for j,u in enumerate(['.23227','.23369']):
        assert abs(sqrt(cov[j,j])-R(u)) < R('.000005')
    columns = Matrix([[R(1,i), R(1,i*2**i)] for i in range(1,5)])
    assert (masks*columns).det() == -R(15,1664)
    annual = Matrix([0,-1,3,-2])
    assert (annual.T * Matrix([[1,t,int(t>59594)] for t in (59594,59774,59834,59864)])) == Matrix.zeros(1,3)
    printout = Matrix([-10035,-12111,-13015,-13274])-Matrix([-10064,-12136,-13063,-13304])
    assert list(printout) == [29,25,48,30] and annual.dot(printout) == 59
    assert 8*annual.dot(annual) == 112
    print('PASS Schwarz four table rows, two covariance channels, BIPM eight transfers and one signed contrast')


def force():
    # Coordinates are midpoint readings from the figure. The box is a conditional design.
    y = [R(a+b,2) for a,b in [(919,928),(1134,1144),(1254,1263)]]
    left, right = (y[1]-y[0])/9, (y[2]-y[1])/9
    assert left/right == R(431,239)
    def ratio(rate, step):
        r = (3+step,4-step,5+step)
        a,b,c = [(1+rate*t)*exp(-rate*t)/t**2 for t in r]
        return (a-b)/(b-c)
    reference = ratio(0,R(0))
    assert reference == R(175,81)
    cost = (reference*right-left)/(2*(1+reference))
    assert R('.75021') < cost < R('.75022')
    assert 90/(429228004228873*(429228004228873-R('.09'))) < R('5e-28')
    assert ratio(0,R(1,20)) < left/right
    assert (left+4)/(right-4) == R(503,167)
    assert ratio(1,R(1,20)).evalf(35) > R('3.16') > R(503,167)
    assert ratio(1,R(60,1000)).evalf(35) > R(503,167)
    witness = ratio(1,R(62,1000)).evalf(35)
    needed = (witness*right-left)/(2*(1+witness))
    assert R('1.97306') < needed < R('1.97308') < 2
    assert abs((left+2*needed)/(right-2*needed)-witness) < R('1e-30')
    print('PASS digitized force ratio, inverse-distance transfer cost and bounded corner')


def scope():
    for alias in ['P188','D1-03','D5-04','D2-05','D8-02']:
        body=(directory/(alias+'.md')).read_text()
        assert re.findall(r'^\*\*L(\d+)\b',body,re.M)==list(map(str,range(11))), alias
        for local in re.findall(r'\]\(([^)#]+)',body):
            if not local.startswith(('https://','http://')):
                assert (directory/local).is_file(), local
    print('PASS five eleven-level records and local destinations')


if __name__ == '__main__':
    profile()
    reader()
    clocks()
    force()
    scope()

"""Reproduce the session 77 analytical witnesses. Never run expressions from the dossiers."""
from pathlib import Path
import re
from sympy import I, Matrix, Rational as R, cosh, sinh, diff, exp, log, simplify, sqrt, symbols

here = Path(__file__).resolve().parent


def zero(expr):
    residual = simplify(expr)
    assert residual == 0, residual


def solar():
    t, h, q, scale, baseline, drift, tau = symbols("t h q scale baseline drift tau", real=True)
    field = exp(-q*t)/t
    force = -t**2*diff(field, t)
    zero(force - (1+q*t)*exp(-q*t))
    zero(diff(log(force), q) + q*t**2/(1+q*t))
    radii = [1-h, 1, 1+h]
    weights = Matrix([h-1, 2, -1-h])
    pairs = []
    for radius in radii:
        pair = [baseline + drift*sign*tau - scale*field.subs(t, radius) for sign in (-1, 1)]
        pairs.append(sum(pair)/2)
    contrast = weights.dot(Matrix(pairs))
    zero(contrast.rewrite(exp).expand() - scale*exp(-q)*(exp(q*h)+exp(-q*h)-2))
    zero(contrast.subs(q, 0))
    zero(contrast.diff(h, 2).subs(h, 0) - 2*scale*q**2*exp(-q))
    zero(weights.dot(weights)/2 - 3 - h**2)
    zero(weights.dot(Matrix([(1/r-1)**2 for r in radii])) + 2*h**2/(1-h**2))
    zero((force.subs(t, 1)*exp(q)/(1+q))-1)
    shape = (cosh(q*h)-1)/(h+sinh(q*h))
    zero((shape.diff(q) - h*(h*sinh(q*h)+cosh(q*h)-1)/(h+sinh(q*h))**2).rewrite(exp))
    print("PASS solar slope alias, paired curvature, variance, nonlinear rival and small excursion")


def clock():
    response = Matrix([[-601, 0, 0], [-277, -100, -100], [-878, -100, -100]])/100
    assert response.rank() == 2
    assert response * Matrix([0, 1, -1]) == Matrix.zeros(3, 1)
    weight = R(277, 601)
    assert response[1, :] - weight*response[0, :] == Matrix([[0, -1, -1]])
    s, y = symbols("s y")
    zero((s-weight*y)**2 - ((1+weight)*s**2-weight*(s+y)**2+weight*(1+weight)*y**2))
    assert response[1, 0] + weight*response[0, 0] == -R(554, 100)
    print("PASS clock triangle, invisible moment exchange and matched norm")


def mechanics():
    data = [(R(e, 10), R(n, 100)) for e, n in [
        (1226, 15), (1323, 32), (1292, 17), (1323, 25), (1385, 27), (1333, 20)]]
    count = len(data)
    young, poisson = [sum(col)/count for col in zip(*data)]
    assert (young, poisson) == (R(3941, 30), R(17, 75))
    cov = sum((e-young)*(n-poisson) for e, n in data)/(count-1)
    assert cov == R(871, 3750)
    x, q = symbols("x q", real=True)
    factor = (1-x)/((1+x)*(1-2*x))
    a = factor.subs(x, poisson)
    b = young*factor.diff(x).subs(x, poisson)
    stiffness = a*young
    se2 = sum((a*(e-young) + b*(n-poisson))**2 for e, n in data)/(count*(count-1))
    assert abs(stiffness - R('151.49655')) < R('0.00001')
    assert abs(sqrt(se2) - R('8.09749')) < R('0.00001')
    assert abs(2*a*b*cov/count - R('20.9690')) < R('0.0001')
    assert round(float(sqrt(stiffness*10**9/2300))) == 8116
    slowness2 = (1+I*q)/(1+4*I*q)
    point = R(1, 2)
    slow = (3-I)/sqrt(20)
    zero(slowness2.subs(q, point)-slow**2)
    slope = (diff(slowness2, q)/(2*slowness2)).subs(q, point)
    zero(slope + R(3, 5))
    zero((slow*(1+point*slope)).as_real_imag()[0]-21/(10*sqrt(20)))
    print("PASS six paired rows, covariance and passive relaxation delay")


def stars():
    threshold = R(195, 100)
    nominal = [221, 161, 196, 219]
    faster = [224, 164, 199, 222]
    assert [195-b-2 for b in nominal] == [-28, 32, -3, -26]
    assert [195-b-2 for b in faster] == [-31, 29, -6, -29]
    spin = R("346.5319964608337")
    assert 346 < spin < 716
    slope = (threshold-R("1.61")-R("0.02"))/(spin-346)
    assert R("0.601") < slope < R("0.602")
    cap = R('1.4353')
    assert cap*(1-R(1,11))**2 > R('1.029')
    for mass, printed in zip(['1.007', '1.018', '1.029'], ['.41881', '.42109', '.42336']):
        assert abs(sqrt(R(mass)/cap)/2 - R(printed)) <= R('.000005')
    assert R(10,22)-R(1,2) == -R(1,22)
    print("PASS one-sided rotation margins, strict boundary and electron fraction floor")


def structure():
    for target in ['D7-05','D7-01','D9-02','D5-04','P188']:
        path = here / (target+'.md')
        body = path.read_text()
        assert re.findall(r"^\*\*L(\d+)\b", body, re.M) == list(map(str, range(11))), target
        for link in re.findall(r"\]\(([^)#]+)", body):
            if not link.startswith(('https://','http://')):
                assert (here/link).is_file(), link
    print("PASS eleven levels and local file destinations for each target")


if __name__ == "__main__":
    solar()
    clock()
    mechanics()
    stars()
    structure()

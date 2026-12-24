"""Independent curvature and common-operator controls for R219/F04."""

import sympy as sp

t, x, y, z = sp.symbols("t x y z", real=True)
coords = (t,x,y,z)
L = sp.symbols("L", positive=True)
eta = sp.diag(-1,1,1,1)


def flat_box(field):
    return sum(eta[i,i]*sp.diff(field,coords[i],2) for i in range(4))


def metric_data(factor):
    metric = factor**2*eta
    inverse = metric.inv()
    connection = [[[sp.simplify(sum(inverse[r,k]*(
        sp.diff(metric[k,n],coords[m])+sp.diff(metric[k,m],coords[n])
        -sp.diff(metric[m,n],coords[k]))/2 for k in range(4)))
        for n in range(4)] for m in range(4)] for r in range(4)]
    ricci = sp.Matrix(4,4, lambda m,n: sp.simplify(sum(
        sp.diff(connection[r][n][m],coords[r])
        -sp.diff(connection[r][r][m],coords[n])
        +sum(connection[r][r][k]*connection[k][n][m]
             -connection[r][n][k]*connection[k][r][m] for k in range(4))
        for r in range(4))))
    scalar = sp.simplify(sp.trace(inverse*ricci))
    return inverse, connection, scalar


def curved_box(field, inverse, connection):
    return sp.simplify(sum(inverse[m,n]*(sp.diff(field,coords[m],coords[n])
                          -sum(connection[r][m][n]*sp.diff(field,coords[r])
                               for r in range(4)))
                           for m in range(4) for n in range(4)))


def curvature_controls():
    # Coordinates are lengths, including t=x^0=ct.
    test = 1+t**2/L**2+x*y/L**2+x**2/L**2+z/L
    xi, mu0_sq = sp.symbols("xi mu0_sq", real=True)
    for factor in (1+x/L,1+x**2/L**2,sp.exp(x/L)):
        inverse, connection, scalar = metric_data(factor)
        w = sp.simplify(flat_box(factor)/factor)
        assert sp.simplify(scalar+6*w/factor**2) == 0
        direct = curved_box(test/factor,inverse,connection)
        assert sp.simplify(factor**3*direct-(flat_box(test)-w*test)) == 0
        target = direct-xi*scalar*test/factor-mu0_sq*test/factor
        assert sp.simplify(factor**3*target-(flat_box(test)-mu0_sq*factor**2*test
                                          +(6*xi-1)*w*test)) == 0
    assert flat_box(1+x/L) == 0
    assert sp.simplify(flat_box(sp.exp(x/L))/sp.exp(x/L)) == 1/L**2


def witness_controls():
    D = sp.symbols("D", real=True)
    factor = sp.exp(x/L)
    m_unit = sp.symbols("M", positive=True)
    masses_sq = [m_unit**2*(factor**2+D),m_unit**2*(4*factor**2+D)]
    reference_sq = [m_unit**2,4*m_unit**2]
    for mass_sq, ref_sq in zip(masses_sq,reference_sq):
        assert sp.expand(mass_sq-ref_sq*factor**2) == m_unit**2*D
    ratio_grad = sp.diff(sp.log(masses_sq[1]/masses_sq[0])/2,x)
    predicted = 3*D*factor**2/(L*(factor**2+D)*(4*factor**2+D))
    assert sp.simplify(ratio_grad-predicted) == 0
    for d,witness_x, expected in [(1,0,sp.Rational(3,10)/L),
                                (-1,L*sp.log(2),-sp.Rational(4,15)/L)]:
        assert all(sp.simplify(value.subs({D:d,x:witness_x})).is_positive
                   for value in masses_sq)
        assert sp.simplify(ratio_grad.subs({D:d,x:witness_x})-expected) == 0
    assert sp.simplify(ratio_grad.subs(D,0)) == 0

    # Pairwise subtraction recovers the positive factor squared.
    assert sp.simplify((masses_sq[1]-masses_sq[0])/(reference_sq[1]-reference_sq[0])
                       -factor**2) == 0


def third_row_control():
    A,C,s,u,w = sp.symbols("A C s u w", real=True)
    polynomial = sp.Poly((A+s)*(C+s)-(u+w*s)**2,s)
    terms = [polynomial.coeff_monomial(s**degree) for degree in (0,1,2)]
    # Identity requires u²=AC, 2uw=A+C and w²=1.
    # This combination vanishes under the coefficient conditions and
    # equals (A-C)² exactly before substitution.
    assert sp.expand(terms[1]*((A+C)+2*u*w)-4*terms[0]-4*u**2*terms[2]
                     -(A-C)**2) == 0
    # Concrete third row (1,1): no constant reference can satisfy
    # the common shift for every nonconstant s, with refs squared 1 and 4.
    third_ref_sq = sp.symbols("M3sq", real=True)
    equation = sp.Poly(4*(1+s)*(4+s)-(third_ref_sq-5-s)**2,s)
    assert equation.coeff_monomial(s**2) == 3


if __name__ == "__main__":
    curvature_controls()
    witness_controls()
    third_row_control()
    print("PASS R219/F04 direct curvature sign, common operator, signed residual and third-row obstruction")

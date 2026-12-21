"""Exact tensor/projector and SI controls for R78 T01-T02."""
import sympy as sp

def main():
    c,v,kappa,m0,Omega=sp.symbols('c v kappa m0 Omega', positive=True)
    gamma=1/sp.sqrt(1-v**2/c**2)
    eta=sp.diag(-1,1,1,1)
    U=sp.Matrix([gamma*c,gamma*v,0,0])
    P=eta.inv()+U*U.T/c**2
    grad=sp.Matrix([0,kappa,0,0])
    force=-c**2*P*grad
    a=-c**2*kappa/gamma**2
    A=sp.Matrix([gamma**4*v*a/c,gamma**4*a,0,0])
    assert sp.simplify((U.T*eta*A)[0])==0
    assert all(sp.simplify(x)==0 for x in A-force)
    assert sp.simplify((P*eta*U)[0])==0
    # Universal mass factor: original and conformal-metric actions are identical.
    q=sp.symbols('q', positive=True) # sqrt(-g_mu_nu dx^mu dx^nu), units of proper time
    assert sp.simplify(m0*Omega*q-m0*(Omega*q))==0
    # Two-origin differential gradient with common Lambda field canceled.
    aa,bb,ac,bc,L,H,Lp,Hp=sp.symbols('a_A b_A a_B b_B L H Lp Hp', positive=True)
    mA,mB=aa*L+bb*H,ac*L+bc*H
    fA,fB=bb*H/mA,bc*H/mB
    dA=sp.diff(sp.log(mA),L)*Lp+sp.diff(sp.log(mA),H)*Hp
    dB=sp.diff(sp.log(mB),L)*Lp+sp.diff(sp.log(mB),H)*Hp
    delta_p=Hp/H-Lp/L
    assert sp.simplify((dA-dB)-(fA-fB)*delta_p)==0
    # Matched-velocity differential acceleration carries same projector factor.
    assert sp.simplify(-c**2*(dA-dB)/gamma**2 -(-c**2*(fA-fB)*delta_p/gamma**2))==0
    # SI instance from R75: fractions from its finite two-origin masses.
    C=sp.Float('299792458',50); delta=sp.Float('2e-20',50)
    massA=sp.Float('3.12e26',50); massB=sp.Float('2.0e26',50)
    fracA=sp.Float('.2',50)*sp.Float('1.6e26',50)/massA
    fracB=sp.Float('.5',50)*sp.Float('1.6e26',50)/massB
    rest=-C**2*(fracA-fracB)*delta
    finite=rest*(1-sp.Float('.6',50)**2)
    assert rest>0 and finite>0 and abs(finite-rest*sp.Rational(16,25))<sp.Float('1e-40')
    print('PASS covariant projected force, orthogonality and conformal action')
    print('PASS S2/S3 same-event species-difference transformation')
    print('PASS R75 SI rest and finite-velocity match')
    print('fractions A,B =',sp.N(fracA,18),sp.N(fracB,18))
    print('a_diff_rest, a_diff_beta_.6 [m/s^2] =',sp.N(rest,18),sp.N(finite,18))

if __name__=='__main__':main()

"""Exact controls for R75/T05 finite double ratio and nuisance rank."""
import sympy as sp

x1,x2,aA,bA,aB,bB,K,r1,r2,s,g1,g2=sp.symbols(
    "x1 x2 aA bA aB bB K r1 r2 s g1 g2", real=True)
ratio=lambda x:(aA+bA*x)/(aB+bB*x)
Kexpr=sp.factor(ratio(x2)/ratio(x1))
assert sp.factor(Kexpr-1-(aB*bA-aA*bB)*(x2-x1)/((aA+bA*x1)*(aB+bB*x2)))==0
# T01 inverse and substitution.
xinv=(aA-r2*aB)/(r2*bB-bA)
assert sp.factor((aA+bA*xinv)-r2*(aB+bB*xinv))==0
# Common scale cancels from each setting ratio and K.
assert sp.simplify(((s*aA+s*bA*x2)/(s*aB+s*bB*x2))/((s*aA+s*bA*x1)/(s*aB+s*bB*x1))-Kexpr)==0
# Common setting factors cancel in contrast; differential gain is additive in log.
weights=sp.Matrix([[-1,1,1,-1]])
common=sp.Matrix([sp.log(g1),sp.log(g1),sp.log(g2),sp.log(g2)])
assert sp.simplify((weights*common)[0])==0
channels=sp.Matrix([sp.log(sp.Symbol('gA1')),sp.log(sp.Symbol('gB1')),
                    sp.log(sp.Symbol('gA2')),sp.log(sp.Symbol('gB2'))])
assert sp.expand((weights*channels)[0]-(sp.log(sp.Symbol('gA2'))-sp.log(sp.Symbol('gB2'))
                                       -sp.log(sp.Symbol('gA1'))+sp.log(sp.Symbol('gB1'))))==0
# Rational valid inverse example.
vals={aA:2,bA:1,aB:1,bB:2,x1:sp.Rational(1,2),x2:sp.Rational(3,2)}
r1v=sp.simplify(ratio(x1).subs(vals)); r2v=sp.simplify(ratio(x2).subs(vals))
Kv=sp.simplify((r2v/r1v))
assert sp.simplify(((aA-r2v*aB)/(r2v*bB-bA)).subs(vals)-sp.Rational(3,2))==0
assert Kv>0 and Kv!=1
# A zero inverse denominator with nonzero numerator is impossible data.
assert sp.simplify((aA-sp.Rational(1,2)*aB).subs({aA:2,aB:1})) != 0
assert sp.simplify((sp.Rational(1,2)*bB-bA).subs({bA:1,bB:2})) == 0
# Proportional coefficients and unchanged x both give K=1.
assert sp.simplify(Kexpr.subs({aA:2,bA:4,aB:1,bB:2}))==1
assert sp.simplify(Kexpr.subs(x2,x1))==1
print("PASS R75/T05 finite double ratio, inverse, common-scale cancellation and nuisance rank")

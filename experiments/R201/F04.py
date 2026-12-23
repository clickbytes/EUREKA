"""R201/F04. Exact stationary boost and free-baseline counterexample."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


beta, U, F, stress = sp.symbols("beta U F sigma", real=True)
energy = U+2*beta*F+beta**2*stress  # r E'
momentum = beta*(U+stress)+(1+beta**2)*F  # r c p'
reading = (energy-beta*momentum)/(1-beta**2)
equal(reading, U+beta*F)
equal((reading+reading.subs(beta, -beta))/2, U)

r, r1, r2 = sp.symbols("r r1 r2", positive=True)
H, B, J = sp.symbols("H B J", real=True)
gap = r*(H-U)+B-J*(1-r**2)/2
anchored = gap.subs(H, U-B)
equal(anchored, (1-r)*(B-(1+r)*J/2))
equal(anchored.subs(r, 1), 0)
rows = sp.Matrix([anchored.subs(r, t) for t in (r1, r2)]).jacobian([B, J])
equal(rows.det(), (1-r1)*(1-r2)*(r1-r2)/2)

free = gap.subs({B: J*(1+r1*r2)/2, H: U-J*(r1+r2)/2})
equal(free, J*(r-r1)*(r-r2)/2)
example = gap.subs({U: 200, H: 136, B: 80, J: 130})
for speed in (sp.Rational(4, 5), sp.Rational(12, 13)):
    equal(example.subs(r, sp.sqrt(1-speed**2)), 0)
equal(example.subs(r, 1), 16)
print("R201 F04: stationary cancellation, rest anchor and free-baseline witness PASS")

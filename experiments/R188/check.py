"""R188. Exact controls for rest-energy changes of two recoiling bodies."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


U, V, D, Q, W = sp.symbols("U V D Q W", positive=True)
r = sp.symbols("r", nonnegative=True)  # 0 <= r <= 1
S = U+V
A = D*(2*V-D)
B = Q*(2*U+Q)
packet = (1-r**2)*W**2

# F01. Both energies and c times exchanged momentum are in joules.
donor = (V-W)**2-r**2*W**2-(V-D)**2
receiver = (U+W)**2-r**2*W**2-(U+Q)**2
equal(donor, A-2*V*W+packet)
equal(receiver, 2*U*W+packet-B)
equal(receiver-donor, 2*S*W-A-B)
equal(((V-W)+(U+W))**2-(-r*W+r*W)**2, S**2)

# F02. The smaller root alone permits V-W>rW and a timelike donor.
# L denotes the positive radical, not the energy V-W.
L = sp.sqrt((V-D)**2+r**2*A)
w = A/(V+L)
equal(L**2, V**2-(1-r**2)*A)
equal(donor.subs(W, w), 0)
equal(V-(1-r**2)*w, L)
equal(w.diff(r), -r*w**2/L)
equal(w.diff(D), (V-D)/L)
equal(w.subs(r, 1), A/(2*V))
# Resolve sqrt((V-D)^2) using V-D>0, not by squaring away its sign.
remnant = sp.symbols("remnant", positive=True)
equal(w.subs({r: 0, V: D+remnant}), D)
equal(w.subs(D, V), V/(1+r))  # excluded boundary, not a massive endpoint
equal(w.subs(D, 0), 0)

# F03. Two equal rays at axial cosine r and opposite transverse directions.
transverse = sp.sqrt(1-r**2)
equal(transverse**2+r**2, 1)
equal((transverse-transverse)/2, 0)
gain = sp.sqrt(U**2+2*S*w-A)-U
equal(receiver.subs({Q: gain, W: w}), 0)
equal(gain.subs(r, 1), sp.sqrt(U**2+U*A/V)-U)
balanced_square = sp.factor((U**2+2*S*w-A).subs({r: 0, V: D+remnant}))
equal(sp.sqrt(balanced_square)-U, D)
equal((D-Q)*(2*U+D+Q)-2*S*(D-W), receiver-donor)
# Rationalize each positive kinetic energy separately.
equal((D-W)*(2*V-D-W)-r**2*W**2, donor)
equal((W-Q)*(2*U+W+Q)-r**2*W**2, receiver)
equal(D-W+W-Q, D-Q)

# F04. Fix Q. At W=V/(1+r) the donor becomes null or vanishes.
M = sp.sqrt(U**2+(1-r**2)*B)
required = B/(U+M)
equal(receiver.subs(W, required), 0)
equal(required.diff(r), r*required**2/M)
balanced_inverse = sp.factor((U**2+(1-r**2)*B).subs(r, 0))
equal(B/(U+sp.sqrt(balanced_inverse)), Q)
equal(required.subs(r, 1), B/(2*U))
mass2 = V**2+B-2*S*required
equal((V-required)**2-r**2*required**2, mass2)
equal(donor.subs({W: required, D: V-sp.sqrt(mass2)}), 0)
ceiling = 2*S*V/(1+r)-V**2
equal(receiver.subs(W, V/(1+r)), ceiling-B)
equal(ceiling.subs(r, 0), V*(2*U+V))
equal(ceiling.subs(r, 1), U*V)
equal(ceiling.diff(r), -2*S*V/(1+r)**2)
equal(ceiling.subs(r, 2*S*V/(B+V**2)-1), B)
# At U=4,V=5,Q=2, r=1 is excluded by equality. Balanced transfer is allowed.
boundary = {U: 4, V: 5, Q: 2}
equal((ceiling-B).subs(boundary).subs(r, 1), 0)
require((ceiling-B).subs(boundary).subs(r, 0) > 0)

# F05. Taylor coefficients at zero transfer with U,V,r fixed.
equal(w.diff(D).subs(D, 0), 1)
equal(w.diff(D, 2).subs(D, 0)/2, -r**2/(2*V))
equal(gain.subs(D, 0), 0)
equal(gain.diff(D).subs(D, 0), 1)
equal(gain.diff(D, 2).subs(D, 0)/2, -r**2*(1/U+1/V)/2)
example = {V: 5, U: 4, D: 1}
equal(w.subs(example).subs(r, 1), sp.Rational(9, 10))
equal(gain.subs(example).subs(r, 1), sp.sqrt(sp.Rational(116, 5))-4)
equal(gain.subs(example).subs(r, 0), 1)
# A common boost along the exchanged momentum preserves each endpoint norm.
beta, energy, momentum = sp.symbols("beta energy momentum", real=True)
equal(((energy-beta*momentum)**2-(momentum-beta*energy)**2)/(1-beta**2),
      energy**2-momentum**2)

print("R188 F01–F05: two shells, recoil, inverse, excluded boundary and expansion PASS")

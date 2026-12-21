# R83 · T05 General potential trace for a conformally improved scalar

**Status:** classical on-shell identity in flat four-dimensional spacetime, natural units and signature `(-,+,+,+)`. No quantum anomaly or curved-space completion is included.

## Derivation

Take a real scalar with canonical kinetic term, potential V(phi), equation of motion `box phi=V'(phi)`, and improved stress tensor sign fixed as `+xi(eta_mn box-partial_m partial_n)phi²`. In four dimensions the canonical trace is `-(partial phi)²-4V`. The improvement adds `3xi box(phi²)=6xi[(partial phi)²+phi V']`. Therefore

`T=(6xi-1)(partial phi)²+6xi phi V'-4V`.

At the conformal value `xi=1/6`, derivative terms cancel and

`T=phi V'(phi)-4V(phi)`.

For a monomial `V=lambda_n phi^n`, its trace contribution is `(n-4)lambda_n phi^n`. In particular `V=m²phi²/2` gives `T=-m²phi²` (the STO/objectivity T2 expression); a classical quartic `lambda phi⁴/4` contributes zero; and a constant `V0` contributes `-4V0`. For

`V=m²phi²/2 + lambda phi⁴/4 + V0`,

`T=-m²phi²-4V0`.

The constant does not change the scalar equation of motion but shifts the local stress trace by `-4V0`. In the R81 trace-subtracted source `T_mn-<T>g_mn/4`, a spacetime-constant shift `T_mn -> T_mn - V0 g_mn` changes `<T> -> <T>-4V0` and cancels exactly. This is the classical constant-vacuum-shift cancellation. A spacetime-dependent “constant term” is not a vacuum shift and does not cancel by that argument.

## Scope and comparison

STO/objectivity trace.py T2 uses the massive on-shell Klein–Gordon equation and derives the improved conformal trace `-m²phi²`. This is the mass-term special case of the general identity. Quartic classical scale invariance is not a claim of quantum tracelessness: running couplings and curvature-dependent terms can generate a trace anomaly, which is outside this calculation. No arbitrary potential is asserted stable; signs of lambda_n and V0 are algebraic only. A nontrivial field can have pointwise trace zero at nodes or cancellations without an identically traceless theory.

R81's closure applies to a finite history average under its separate global assumption. The local formula alone does not determine `<T>`, the history, or a cosmological constant. Constant shift cancellation is a statement about the trace-subtracted source, not a proof of the closure condition or a full field-equation solution.

## Verification

`potential_check.py` verifies the improved trace from the canonical trace plus improvement, monomial cases, the mixed mass/quartic/constant expression, and exact constant-shift cancellation. Rational polynomial controls and 50-digit point checks cover the zero-field and quartic limits. All fields/potentials use natural units; in four dimensions V and T have mass dimension four.

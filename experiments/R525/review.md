# Independent review · R525

## Mandatory

No mathematical correction found in W1–W5 under the stated assumptions. In W1 the source subtraction gives `g²` exactly when the same `h` enters both sources, `f_1≠f_2`, and the instantaneous measurements share the field and calibration. Reversing the ordered test pair flips both `η` and `d`, leaving `F_i=η_i/(2d_i)` unchanged; reversing the source subtraction flips numerator and denominator together, leaving `P` unchanged. The clock-versus-force slope conversion `a=mk` follows from `Y=Y_0+ku` and `P=au+b`.

The W2 implication is valid on a connected open interval in the canonical coordinate `x`, for `u∈C²` and an exact pointwise identity `u'²=au+b`. For `a≠0`, `u'(2u''-a)=0`; on the open set where `u'≠0`, `u''=a/2`. Continuity extends this across a dense such set. Any open plateau would have to meet the quadratic branch at its vertex, where the second derivatives disagree, contradicting `C²`; a nonconstant solution is therefore the stated quadratic. The `a=0` branches are also correct: `b<0` impossible, `b=0` constant, and `b>0` affine with fixed derivative sign on the connected interval. C¹ regularity alone permits the stated plateau/vertex join, so the regularity distinction is material.

The annular radial construction in W4 has `||∇u||²=au+b` while its Cartesian Hessian varies, so it is not a quadratic polynomial in canonical Cartesian fields. The transverse `λy³` deformation preserves values and first derivatives on `y=0` but breaks the relation away from that trajectory. The W5 polynomial perturbation has zero value and first derivative at every finite sample and is nonquadratic for nonzero coefficient and at least two sample points; it therefore defeats finite-point uniqueness even if those field positions are known. It does not by itself preserve an externally fixed global dynamical history, as the notes correctly delimit.

## Optional

- State the unavoidable global sign ambiguity: the force contrast determines `g²`, not the sign of `g`; canonical coordinate reflection reverses `g` without changing the quadratic law. The sign of the clock-rate prediction additionally needs the signed field velocity and calibrated clock direction.
- Clarify that “visited interval” means an interval of canonical coordinate values on which the pointwise identity holds, not merely a set of finitely many time samples. Differenced/averaged observations need regularity and a common instantaneous or matched-gate model before the inverse theorem applies.
- The exact pinned inputs are consistent: R448/R454/R492 support only the conditional one-field/free-fall and scale examples; R517 supplies the preceding common-source subtraction model; R511's quadratic field is a proposed example, not evidence that the hypotheses hold. The R525 checker tests identities and witnesses but does not verify the written C² density/plateau argument or establish physical model validity.

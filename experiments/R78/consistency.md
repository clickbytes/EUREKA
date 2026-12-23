# R78 · T05 clock/free-fall/optical consistency condition

**Status:** conditional local relation in the pinned mass-proportional model. No empirical bound or universal transition law is inferred.

## Differential clock and free-fall gradients

Let the positive scale ratio be `x=H/Lambda`, `delta=ln x`, and let a body species i have source S2 mass `m_i=a_i Lambda+b_i H`. Its local logarithmic mass sensitivity is `s_i=d ln m_i/d delta=b_iH/m_i`, in `[0,1]`. In the prescribed static scalar-mass model, at rest and in the same external metric, the species acceleration is

`a_i=a_common - c² s_i grad(delta)`.

The common metric/gravitational term cancels at the same event, so

`a_A-a_B=-c²(s_A-s_B) grad(delta)`.

If a clock transition frequency is proportional to the same body's total mass, its local frequency ratio has gradient

`grad ln(nu_A/nu_B)=(s_A-s_B)grad(delta)`.

Therefore the differential local consistency condition is

`a_A-a_B = -c² grad ln(nu_A/nu_B)`.

Units: the log gradient is m⁻¹; multiplying by c² gives m/s². This requires the same field, same event, same rest/speed convention, common metric acceleration, and the mass-proportional frequency premise. At matched nonzero speed, the flat scalar-force result carries the common `1/gamma²` factor from P028; compare both bodies at the same velocity. Unmatched speeds do not cancel that factor. Additional non-gravitational forces invalidate the simple relation unless measured and removed.

If transitions instead have sensitivities `kappa_i=d ln nu_i/d delta` not equal to whole-body `s_i`, then

`grad ln(nu_A/nu_B)=(kappa_A-kappa_B)grad(delta)`,

and the consistency residual is `-c²[(s_A-s_B)-(kappa_A-kappa_B)]grad(delta)`. A species-dependent D3-008 coordinate-rate exponent adds `+(beta_A-beta_B)grad ln N` to the observed ratio gradient; that exponent is a phenomenological violation parameter, not predicted by D3-001. One must subtract or constrain it before comparing with the scalar free-fall term.

## Explicit confound

Take two bodies with identical total-mass sensitivities `s_A=s_B=0.4`, but choose different clock transitions with `kappa_A=0.8`, `kappa_B=0.2`. Let `grad(delta)=10^-30 m^-1`, and set the D3-008 exponent difference to zero. Then the differential free-fall term is exactly zero, while the clock ratio gradient is `0.6×10^-30 m^-1`. Its naive acceleration-equivalent magnitude is `c²` times this, `5.392×10^-14 m/s²`. A transition shift could therefore look like a free-fall/clock inconsistency even with no body-composition differential acceleration. The example is algebraically allowed and synthetic; it illustrates why total rest mass cannot be substituted for an uncalibrated transition sensitivity. R75's two-level example already showed that such a transition coefficient can differ from the whole-mass coefficient.

## Relation to D3 and E8

D3-001 says a universal local change of units rescales all masses/frequencies together and proper time inversely, preserving cycle counts, null curves and free-fall worldlines. Such a common scale cannot create a differential clock ratio or differential acceleration. D3-008 parameterizes a possible species-dependent lapse exponent; only exponent differences affect same-place comparisons, and its own text states the programme does not derive such a mechanism.

STO E8 factorizes a weak static metric into a universal conformal scale share `xi` and a GR-form remainder. Its weak-field PPN parameter is `gamma_PPN=1-2xi`; slow matter responds to the full Newtonian potential U while light deflection sees `2(1-xi)U`. This `xi` is a share of the gravitational potential and is distinct from S2 species sensitivity `s_i`. If the species sensitivities also coincide, `s_A=s_B`, the differential scalar-force and mass-proportional clock-ratio gradients both vanish, regardless of xi. A universal metric share alone does not enforce equal species coefficients. See [R206/F01](../R206/F01.md). E8's optical result supplies a separate constraint on the universal metric/scale split; it does not determine transition sensitivities or replace the local gradient condition. D3-001's conformal invariance of null curves is consistent with the optical factorization.

## Source status and limitations

Objectivity `scale.py` S2/S3 assumes the two-origin mass and derives rest acceleration `-c² grad ln m`; P028 supplies its finite-speed scalar-action version `a=-(c²/gamma²)grad ln m`. D3-001 is a conditional change-of-units theorem under universal rescaling. D3-008 is a parameterization of possible nonuniversal lapse exponents and explicitly says the programme predicts no such difference. STO E8 is a checked weak-field optical factorization with a universal share. The chain is conditional on these separate premises and on frequency proportionality to total mass. Real transition sensitivities, composition-dependent forces, environmental shifts, and differential gains need independent calibration.

## Verification

`consistency_check.py` verifies S2 sensitivities, P028 acceleration and the differential identity symbolically, checks the D3-008 correction term, and evaluates the confound in SI. It also checks the universal-sensitivity and zero-gradient limits exactly.

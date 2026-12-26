# R560 independent audit · Session 75

Reviewed the dossier at `040a117604dcc8c2a5e54073e5267014453c6980` against the stated conditional square-response model. Scope: nominal plate/exposure, signed contrasts, two source mass assumptions, and transfer through exact reading conventions. No edits outside this review file.

## Exact algebra and signed contrast

The four center readings and their three contrasts are consistent. The contrast rows annihilate the common additive zero. For the proposed pair, direct exact evaluation gives `P=3A/2048>0` and `Q=21A/16384>0`; the one-mode implication from R559 excludes that joint sign pattern. The stated l1 row norms 4 and 7 correctly propagate coordinatewise reading errors. This is a valid conditional separation result for the specified positive incoherent pair and the specific R559 exposure law.

The finite-width construction is not a centered uniform timing plate in proper time. The probability density in relative coordinate is `r²/Z_h`; its mean is `(1+h²)/(1+h²/3)>1`. Thus `jT` is the midpoint of the support (the nominal center), while the exposure centroid is later. This does not invalidate the bounds, which are centered on the symmetric support coordinate and explicitly use its even uniform average after the shaped weighting. It is a mandatory terminology/interpretation correction wherever “centered plate” or “centered exposure” could be read as a centroid claim: call it a midpoint-centered, shaped gate, and state the centroid shift. The actual kernel in proper time is normalized with units `1/time`, as given.

## Source masses and physical scale

The proof is in dimensionless `p=ωT` and dimensionless amplitudes. The two assumed modes are independent positive contributions at `p1=arcsin(1/4)` and `p2=π/2`, with a stipulated response-amplitude ratio `1:1/512`. The algebra does not derive either this ratio or the existence of two modes from two source masses. In particular, mapping `p2/p1` to an illustrative mass ratio requires a specified dispersion relation `ω(m)`, and mapping the response amplitudes to source masses requires a coupling, composition, source preparation, and calibration law. R513's illustrative mass interval alone cannot supply those links. The quoted year spans are therefore conditional scale illustrations, not consequences of the signed-contrast theorem. State these independent mass/frequency/amplitude assumptions explicitly and do not call the pair a mass prediction.

## Reading transfer and exactness

For an arithmetic average of the scale response, the BE2 bound is sound under the declared common relative density and proper-time gate, and the two error boxes are propagated through the linear contrast rows. For a log clock, the transfer is conditional on the exact law `Y=Y0+k ln(1+S)`, known nonzero signed `k`, a constant baseline/zero across all four epochs, fixed other sensitivities, and the stated exposure order. The calculations distinguish averaging the scale then logging from averaging log readings; the latter needs the BE4 amplitude-envelope argument. The unknown positive relative baseline cancels in the contrast ratio, but the result does not follow from a differential sensitivity alone, nor from the first-order N12 statement. These restrictions are present in the dossier and must remain attached to its headline conclusion.

The finite-gate error estimates bound the generating pair. The competitor transfer additionally uses the log contrast data to bound its own amplitude without an external cap. This is a meaningful part of the proof and should not be shortened to “small gates preserve the sign test,” which would omit the high-frequency/high-amplitude issue. The exact reading claim is an implication within the declared shared kernel and calibration model, not an instrument-independent reading identity.

## Checker

Command: `.venv/bin/python -B experiments/R560/check.py`

Full output:

```text
PASS BE1 algebraic pair, original-reading signs and absolute budgets [33/512, 15/256, 27/512, 735/16384]
PASS BE2 shaped average and square-root range at fixed nonzero duration
PASS BE3 strict signs across all phase lobes with the two error boxes
PASS BE4 log exposure and bound-free envelope V<8A, final discrepancy <A/10000
PASS BE5 complete-period mass, disjoint supports, illustrative mass ratio
```

No checker failure. Mandatory correction: qualify the plate as midpoint-centered rather than centroid-centered and explicitly preserve the independent, un-derived mass-to-frequency and amplitude assumptions. No physical or empirical validation follows from these exact controls.

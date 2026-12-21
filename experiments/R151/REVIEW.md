# R151 independent review

## Scope

Reviewed `proof.md` and `check.py` for adversarial same-record worlds, branch separation and sharpness, sign conventions, and whether the executable certificate covers the prose claims. Ran `.venv/bin/python experiments/R151/check.py`; all printed checks passed. This is an analytical review, not a reconstruction of every CAD projection cell or a detector validation.

## Adversarial record and sharpness

The nominal two-world control is internally consistent. The two exact roots `t=0` and `t=1/16` both pass the stated positivity and ratio conditions. Their first-state rest predictions are `2` and `535/372`, so their separation is `209/372` and the midpoint is `1279/744`. Thus the closed error bands first touch at `epsilon=209/744`; an observation of exactly 2 rejects the upper world only for `epsilon<209/372`. The sign of this comparison agrees with the stated root ordering.

For the four-work example at `w=.001`, the checker returns the common corner D branch rest values `1.6972138422168` and `1.6304620033087`. Their midpoint is approximately `1.66383792276`, and each requires error `0.03337591945`; therefore `.033` is separated and `.034` admits the claimed same reading. This is a direct adversarial shared-record witness with distinct admissible roots. At `w=.0001`, the corresponding half-gap is `0.26579935741`, consistent with the stated channel threshold. The corner choices and sign of the midpoint errors are correct.

The clipped four-work corner signs are supported by exact rational interval enclosures on `[-.02,.09]`, and the fold bracket is checked as the first positive discriminant zero in the specified cap. The single-work discriminant and root-separation values reproduce numerically from the exact expressions. The R151 script uses no grid or simulation.

## Limitations and points to retain

- The exact zero-error alias for boxes at/above the fold with *different latent work vectors* rests on the local implicit-function continuation argument in the proof. The checker verifies a positive Jacobian on the certified strip but does not construct the two nearby work vectors or independently certify they stay inside the larger clipped box. The text correctly presents this as a local argument and restricts it to the larger box where the fold corner is interior; keep that scope explicit.
- The general CAD paragraph is a proposed decision procedure, not an executed completeness proof. No claim that the large-box projection was run or that all output cells were enumerated is supported by this run.
- The independent extra-setting calculation checks the strict inequality implying predicted `x_3^2<12` over the indicated strip. The checker does not explicitly reconstruct the lower-branch interpolation and its response at the new setting; that design claim remains conditional on the model formulas and the described interpolation.
- The monotonicity and interval-image arguments use the stated model, clipped independent work bounds, shared raw gain, one reference error, and ratio-admissibility constraints. They do not address correlated errors or alternative detector laws.
- All work, mass, scale, and gain sign statements were reviewed as conditional algebra. In particular \(0\le w\), \(Q'>0\), \(t<1/4\), and the branch ratio domain are material; no extrapolation beyond them is justified.

## Outcome

No sign error or contradictory same-record threshold was found in the checked controls. The `.034` common-record construction is a useful exact-target numerical witness (reported to the displayed precision); the fold-based zero-error alias and general decision completeness remain proof-level/local claims rather than outputs of the checker. The checker passes, but does not certify the physical premises or every prose inference.
